"""Check the published Loon plugin and optionally download its pinned dependencies."""
import argparse
import hashlib
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
BASE = "https://raw.githubusercontent.com/jimmyfine/Loon-App-AdBlock/main/"
PLUGIN = "SelectedApps.lpx"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_remote(pair):
    url, expected = pair
    with urlopen(quote(url, safe=":/%"), timeout=25) as response:
        data = response.read(6_000_000)
    require(sha(data) == expected, "文件内容变化 " + url)


def main(online):
    for line in (ROOT / "checksums.sha256").read_text().splitlines():
        expected, filename = line.split("  ", 1)
        require(sha((ROOT / filename).read_bytes()) == expected, filename)
    plugin = (ROOT / PLUGIN).read_text(encoding="utf-8")
    require(plugin.startswith("#!name = 精选App去广告合集\n"), "插件名称")
    require("#!icon = " + BASE + "AppStore.png" in plugin, "图标路径")
    sources = re.search(r"(?m)^#!source = (.+)$", plugin).group(1).split(", ")
    for branch in ("main", "refs/heads/main"):
        url = BASE.replace("/main/", "/" + branch + "/") + PLUGIN
        require(sha(url.encode()) in sources, "订阅地址校验值")
    hosts = re.search(r"(?m)^hostname = (.+)$", plugin).group(1).split(", ")
    require(len(hosts) == len(set(hosts)), "重复主机名")
    require(all(re.fullmatch(r"[A-Za-z0-9.-]+", h) for h in hosts), "MitM 范围")
    rules = re.findall(r"(?m)^DOMAIN(?:-SUFFIX)?,([^,]+),REJECT$", plugin)
    require(len(rules) == len(set(rules)) and not set(rules) & set(hosts), "域名冲突")
    args = set(re.findall(r"(?m)^([^=\n]+) = (?:switch|input),", plugin))
    require(set(re.findall(r"\$\{([^}]+)\}", plugin)) <= args | {"url", "request.method"}, "未定义的参数")
    actions = []
    for line in plugin.splitlines():
        if not line.startswith(("request if ", "response if ")):
            continue
        pattern = line.split(" ~= /", 1)[1].split(" then ", 1)[0].rsplit("/", 1)[0]
        require(pattern.startswith("^http"), "正则缺少 URL 起点")
        re.compile(pattern)
        actions.append((line.split(" if ")[0], pattern))
    require(len(actions) == len(set(actions)), "同阶段重复规则")
    tags = re.findall(r'with tag="([^"]+)"', plugin)
    require(len(tags) == len(set(tags)), "重复脚本标识")
    scripts = set(re.findall(r'then script\("([^"]+)"', plugin))
    lock = dict(re.findall(r"\]\((https://raw\.githubusercontent\.com/[^/]+/[^/]+/[0-9a-f]{40}/[^)]+)\)\|`([0-9a-f]{64})`", (ROOT / "SCRIPTS.md").read_text(encoding="utf-8")))
    require(scripts == set(lock) and scripts, "脚本清单不一致")
    print(f"通过 {len(rules)} 条域名规则，{len(actions)} 条复写和脚本，{len(hosts)} 个 MitM 主机，{len(scripts)} 个外部脚本")
    if online:
        for name in (PLUGIN, "AppStore.png"):
            lock[BASE + name] = sha((ROOT / name).read_bytes())
        with ThreadPoolExecutor(5) as pool:
            list(pool.map(check_remote, lock.items()))
        print(f"远程文件校验通过，共 {len(lock)} 个")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--online", action="store_true", help="下载并校验插件、图标和脚本，不执行脚本")
    try:
        main(parser.parse_args().online)
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))

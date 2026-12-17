#!/usr/bin/env python3
"""Generate a self-hosted SVG dashboard from the GitHub public REST API."""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

OWNER = "pallavibehurageek-cyber"
API = "https://api.github.com"
ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "github-dashboard.svg"
PALETTE = ["#22D3EE", "#A78BFA", "#FB7185", "#34D399", "#FBBF24", "#60A5FA"]


def api_get(url: str):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "github-profile-dashboard",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=25) as response:
        return json.loads(response.read().decode("utf-8"))


def escaped(value) -> str:
    return html.escape(str(value), quote=True)


def fetch_profile_and_repositories():
    profile = api_get(f"{API}/users/{OWNER}")
    repositories = []
    page = 1
    while True:
        batch = api_get(
            f"{API}/users/{OWNER}/repos?type=owner&sort=updated&per_page=100&page={page}"
        )
        if not batch:
            break
        repositories.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return profile, repositories


def fetch_language_totals(repositories):
    totals = {}
    # The most recently updated 30 repositories provide a useful, bounded language sample.
    selected = sorted(
        repositories,
        key=lambda repo: repo.get("pushed_at") or "",
        reverse=True,
    )[:30]
    for repo in selected:
        if repo.get("fork") or repo.get("archived"):
            continue
        try:
            languages = api_get(f"{API}/repos/{OWNER}/{repo['name']}/languages")
            for language, byte_count in languages.items():
                totals[language] = totals.get(language, 0) + int(byte_count)
        except (urllib.error.HTTPError, urllib.error.URLError, KeyError, ValueError):
            language = repo.get("language")
            if language:
                totals[language] = totals.get(language, 0) + 1
    return sorted(totals.items(), key=lambda item: item[1], reverse=True)[:6]


def build_svg(profile, repositories, languages):
    public_repos = int(profile.get("public_repos", len(repositories)))
    followers = int(profile.get("followers", 0))
    stars = sum(int(repo.get("stargazers_count", 0)) for repo in repositories)
    forks = sum(int(repo.get("forks_count", 0)) for repo in repositories)
    language_total = sum(value for _, value in languages) or 1
    updated = dt.datetime.now(dt.timezone.utc).strftime("%d %b %Y · %H:%M UTC")

    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="470" viewBox="0 0 1120 470" role="img" aria-labelledby="title desc">',
        '<title id="title">Pallavi Behura live GitHub dashboard</title>',
        '<desc id="desc">Automatically refreshed GitHub public repository, follower, star, fork and language statistics.</desc>',
        '<defs>',
        '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0B1024"/><stop offset=".55" stop-color="#17143B"/><stop offset="1" stop-color="#082D43"/></linearGradient>',
        '<linearGradient id="edge" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#22D3EE"/><stop offset=".5" stop-color="#A78BFA"/><stop offset="1" stop-color="#FB7185"/></linearGradient>',
        '<pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="#A5B4FC" stroke-opacity=".08"/></pattern>',
        '</defs>',
        '<rect x="1" y="1" width="1118" height="468" rx="24" fill="url(#bg)" stroke="#6474C8" stroke-opacity=".55" stroke-width="2"/>',
        '<rect x="1" y="1" width="1118" height="468" rx="24" fill="url(#grid)"/>',
        '<text x="38" y="48" font-family="Arial,Helvetica,sans-serif" font-size="15" font-weight="700" letter-spacing="3" fill="#67E8F9">GITHUB / LIVE PROFILE TELEMETRY</text>',
        '<text x="1080" y="48" text-anchor="end" font-family="Arial,Helvetica,sans-serif" font-size="12" fill="#A5B4FC">PUBLIC API SNAPSHOT</text>',
        '<text x="38" y="82" font-family="Arial,Helvetica,sans-serif" font-size="25" font-weight="700" fill="#F8FAFC">Engineering activity at a glance</text>',
    ]

    metrics = [
        ("PUBLIC REPOSITORIES", public_repos, "Repositories visible on GitHub", "#22D3EE"),
        ("FOLLOWERS", followers, "GitHub community", "#A78BFA"),
        ("STARS EARNED", stars, "Across public repositories", "#FB7185"),
        ("FORKS", forks, "Across public repositories", "#34D399"),
    ]
    x_positions = [36, 303, 570, 837]
    for (label, value, sub, accent), x in zip(metrics, x_positions):
        parts.extend([
            f'<rect x="{x}" y="108" width="247" height="112" rx="16" fill="#111B35" stroke="{accent}" stroke-opacity=".65"/>',
            f'<rect x="{x}" y="108" width="247" height="5" rx="2.5" fill="{accent}"/>',
            f'<text x="{x+18}" y="143" font-family="Arial,Helvetica,sans-serif" font-size="11" font-weight="700" letter-spacing="1.5" fill="{accent}">{escaped(label)}</text>',
            f'<text x="{x+18}" y="183" font-family="Arial,Helvetica,sans-serif" font-size="34" font-weight="700" fill="#FFFFFF">{value:,}</text>',
            f'<text x="{x+18}" y="204" font-family="Arial,Helvetica,sans-serif" font-size="11" fill="#94A3B8">{escaped(sub)}</text>',
        ])

    parts.append('<text x="38" y="264" font-family="Arial,Helvetica,sans-serif" font-size="14" font-weight="700" letter-spacing="2" fill="#C4B5FD">TOP LANGUAGES · RECENT PUBLIC REPOSITORIES</text>')
    if not languages:
        parts.append('<text x="40" y="310" font-family="Arial,Helvetica,sans-serif" font-size="14" fill="#CBD5E1">Language metadata is temporarily unavailable. Repository metrics are still refreshed.</text>')
    else:
        for index, (language, amount) in enumerate(languages):
            col = index % 2
            row = index // 2
            x = 40 + col * 535
            y = 300 + row * 48
            pct = 100.0 * amount / language_total
            bar_width = max(8.0, 430.0 * amount / max(v for _, v in languages))
            color = PALETTE[index % len(PALETTE)]
            parts.extend([
                f'<text x="{x}" y="{y}" font-family="Arial,Helvetica,sans-serif" font-size="13" font-weight="700" fill="#F8FAFC">{escaped(language)}</text>',
                f'<text x="{x+485}" y="{y}" text-anchor="end" font-family="Arial,Helvetica,sans-serif" font-size="12" fill="#CBD5E1">{pct:.1f}%</text>',
                f'<rect x="{x}" y="{y+10}" width="485" height="9" rx="4.5" fill="#263451"/>',
                f'<rect x="{x}" y="{y+10}" width="{bar_width:.1f}" height="9" rx="4.5" fill="{color}"/>',
            ])

    parts.extend([
        '<path d="M38 438H1082" stroke="#6474C8" stroke-opacity=".45"/>',
        f'<text x="38" y="456" font-family="Arial,Helvetica,sans-serif" font-size="11" fill="#94A3B8">Updated {escaped(updated)} · GitHub public REST API · Refreshed daily by GitHub Actions</text>',
        '<text x="1082" y="456" text-anchor="end" font-family="Arial,Helvetica,sans-serif" font-size="11" fill="#67E8F9">RTL · DV · DSP · AI HARDWARE</text>',
        '</svg>',
    ])
    return "\n".join(parts)


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    profile, repositories = fetch_profile_and_repositories()
    languages = fetch_language_totals(repositories)
    OUTPUT.write_text(build_svg(profile, repositories, languages), encoding="utf-8")
    print(f"Wrote {OUTPUT} using {len(repositories)} public repositories.")


if __name__ == "__main__":
    main()

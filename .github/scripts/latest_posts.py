"""Rewrites the "Latest writing" section of README.md from the site's blog index.

The site (github.com/colla69/CVHost) builds posts/index.json from its markdown posts. Each line
here is the post's title and the first sentence of its summary, linked with ?from=github so the
site's analytics can tell README readers apart (CVHost #215). Standard library only.
"""
import json
import re
import sys
import urllib.request

INDEX = 'https://colarietitosti.info/posts/index.json'
SITE = 'https://colarietitosti.info'
MAX_POSTS = 3
START, END = '<!-- blog:start -->', '<!-- blog:end -->'


def main():
    with urllib.request.urlopen(INDEX, timeout=30) as response:
        posts = json.load(response)
    posts = sorted(posts, key=lambda post: post['date'], reverse=True)[:MAX_POSTS]
    lines = [line_for(post) for post in posts]

    with open('README.md', encoding='utf-8') as readme:
        text = readme.read()
    if START not in text or END not in text:
        sys.exit('README.md lacks the blog markers')
    section = START + '\n' + '\n'.join(lines) + '\n' + END
    updated = re.sub(re.escape(START) + '.*?' + re.escape(END), lambda _: section, text, flags=re.S)
    with open('README.md', 'w', encoding='utf-8') as readme:
        readme.write(updated)


def line_for(post):
    # The first sentence only: the owner wants one short line per post, not the whole summary.
    first = re.split(r'(?<=[.!?])\s', post['summary'].strip(), maxsplit=1)[0]
    return f"- [{post['title']}]({SITE}/blog/{post['slug']}?from=github): {first}"


if __name__ == '__main__':
    main()

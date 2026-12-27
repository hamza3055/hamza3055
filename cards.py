"""Generate aggregate profile cards. Never log API responses or repository names."""
import json
import os
import re
import sys
from collections import Counter
from datetime import date, timedelta
from html import escape
from pathlib import Path
from urllib.parse import quote
from urllib.request import HTTPRedirectHandler, Request, build_opener

USER = 'hamza3055'
MINT = '#64f6ce'
LIGHT = '#bcdaef'
COLORS = {'Blade':'#ff838a', 'JavaScript':'#f1df5a', 'Dockerfile':'#50bfff',
          'PHP':'#abaaff', 'CSS':'#c287ed', 'HTML':'#ff996a', 'Python':'#6296d6', 'Vue':MINT}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def github_json(path, token):
    request = Request('https://api.github.com' + path,
                      headers={'Authorization': 'Bearer ' + token, 'Accept':'application/vnd.github+json'})
    with build_opener(NoRedirect).open(request, timeout=30) as response:
        return json.load(response)


def languages(token):
    counts = Counter()
    seen = set()
    private = False
    for page in range(1, 101):
        rows = github_json(f'/user/repos?affiliation=owner&per_page=100&page={page}&sort=full_name', token)
        for repo in rows:
            if repo['owner']['login'] != USER or repo['id'] in seen:
                raise ValueError()
            seen.add(repo['id'])
            private |= repo['private']
            # Read only the aggregate byte map, including secondary languages.
            name = quote(repo['name'], safe='')
            sizes = github_json(f'/repos/{USER}/{name}/languages', token)
            if not isinstance(sizes, dict) or any(type(n) is not int or n < 0 for n in sizes.values()):
                raise ValueError()
            counts.update({lang: n for lang, n in sizes.items() if n})
        if len(rows) < 100:
            if not private or not counts:
                raise ValueError()
            return counts, len(seen)
    raise ValueError()


def text(x, y, label, size=23, color=LIGHT, anchor='start'):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" text-anchor="{anchor}">{escape(str(label))}</text>'


def save(name, height, parts):
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" viewBox="0 0 900 {height}" font-family="Arial,sans-serif">',
           '<rect width="100%" height="100%" rx="14" fill="#08182b"/>', *parts, '</svg>']
    Path(name+'.svg').write_text('\n'.join(svg)+'\n')


def size_label(value):
    for unit in ('B', 'KB', 'MB', 'GB', 'TB'):
        if value < 1000:
            return f'{value:.3g} {unit}' if value < 100 else f'{value:.0f} {unit}'
        value /= 1000
    return f'{value:.1f} PB'


def language_card(counts, repo_count):
    total = sum(counts.values())
    top = sorted(counts.items(), key=lambda p:(-p[1],p[0]))
    if len(top) > 8:
        top = top[:7]+[('Other',sum(v for k,v in top[7:]))]
    parts = [text(36,54,'Most used languages',34,MINT),text(864,52,date.today().strftime('%b %Y'),21,LIGHT,'end'),
             text(36,96,f'{total:,} bytes of code across {repo_count} public and private repositories',22)]
    start = 36
    for i,(lang,n) in enumerate(top):
        width = 828*n/total
        color = COLORS.get(lang,['#82acff','#ffa676','#88ecbb','#ce96ff'][i%4])
        x,y = 36+430*(i//4), 194+49*(i%4)
        parts += [f'<rect x="{start:.2f}" y="123" width="{width:.2f}" height="19" fill="{color}"/>',
                  f'<circle cx="{x+8}" cy="{y-8}" r="8" fill="{color}"/>',
                  text(x+28,y,lang if len(lang)<=13 else lang[:12]+'…',22,'white'),
                  text(x+295,y,size_label(n),20,'white','end'),text(x+398,y,f'{n/total:.1%}' if n/total >= .001 else '<0.1%',22,LIGHT,'end')]
        start += width
    save('languages',194+49*(min(4,len(top))-1)+40,parts)


def activity_card():
    url = f'https://github.com/users/{USER}/contributions'
    with build_opener().open(Request(url, headers={'Accept-Language':'en-US'}), timeout=30) as res:
        html = res.read().decode()
    days = dict(re.findall(r'data-date="([0-9-]+)"[^>]*? id="(contribution-day-component-[0-9-]+)"', html))
    values = {key: int(n.replace(',','')) if n != 'No' else 0 for key,n in
              re.findall(r'for="(contribution-day-component-[0-9-]+)"[^>]*>(No|[0-9,]+) contributions? on', html)}
    end = date.fromisoformat(max(days))
    dates = [end-timedelta(days=i) for i in reversed(range(30))]
    nums = [values[days[d.isoformat()]] for d in dates]
    peak = max(1,max(nums))
    parts = [text(36,52,'Daily contributions',32,MINT),
             text(862,52,f'{sum(nums):,} in 30 days',24,LIGHT,'end')]
    for i,n in enumerate(nums):
        x = 33+28*i
        h = round(140*n/peak)
        parts.append(f'<rect x="{x}" y="{240-h}" width="19" height="{h+3}" rx="3" fill="{MINT if n else "#37516a"}"/>')
        if n == peak:
            parts.append(text(x+9,90,n,18,'white','middle'))
        if i in (0,7,14,21,29):
            parts.append(text(max(54,min(845,x+9)),280,dates[i].strftime('%b %d'),19,LIGHT,'middle'))
    save('activity',310,parts)


if __name__ == '__main__':
    try:
        if sys.argv[1] == 'activity':
            activity_card()
        elif os.environ.get('PROFILE_METADATA'):
            language_card(*languages(os.environ['PROFILE_METADATA']))
        else:
            print('::warning::No PROFILE_METADATA secret. Keeping the last language snapshot.')
    except Exception:
        sys.exit('Card refresh failed. Check source availability or token access. No response data logged.')

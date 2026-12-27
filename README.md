![Hamza Waheed Khatana — Backend engineering and AI integration. Open to Werkstudent roles. 5+ years building web applications, 40% lower geo-query latency and 80% less manual deployment work.](./banner.png)

<p align="center">
  <strong><a href="https://www.linkedin.com/in/hamza-waheed-khatana/">LinkedIn ↗</a>　 · 　<a href="#featured-public-projects">Projects</a>　 · 　<a href="#tools-i-use">Tech stack</a>　 · 　<a href="#github-activity">Activity</a></strong>
</p>

I’m Hamza. I build Laravel APIs and integrate AI into everyday tools, from restaurant training to job search. I’m pursuing an **M.Sc. in Computer and Systems Engineering at TU Ilmenau** in Germany.

## Featured public projects

### [Triage Desk ↗](https://github.com/hamza3055/laravel-triage-desk) · AI support inbox

Try a complete support workflow with Docker and no API key. A Redis worker suggests a ticket category, a reviewer makes the final decision, and MySQL keeps both results. Switch to OpenAI for structured classification.

`Laravel 13` `OpenAI Responses API` `Redis` `MySQL` `Docker`

[Try the browser demo](https://hamza3055.github.io/laravel-triage-desk/) · [Docker setup](https://github.com/hamza3055/laravel-triage-desk#try-a-ticket) · [See the architecture](https://github.com/hamza3055/laravel-triage-desk#how-it-works)

### [ShiftGuard ↗](https://github.com/hamza3055/shiftguard) · Scheduling API

What happens when two managers book the same employee at once? I built a PHP API that prevents overlapping shifts and safely handles retries after a timeout. The integration tests race two independent HTTP servers against the same SQLite database.

`PHP 8.4` `SQLite` `Docker` `Concurrency testing`

[Try the booking demo](https://hamza3055.github.io/shiftguard/) · [Read the transaction logic](https://github.com/hamza3055/shiftguard/blob/Main/ShiftStore.php) · [Explore the tests](https://github.com/hamza3055/shiftguard/blob/Main/test.py)

## Selected engineering work

Most of my product work lives in private repositories. Here’s what I built and how it changed the way people used those systems.

### Serendipity · Location search and routing

As backend lead, I cut **geo-query latency by 40%** by optimizing Laravel and Elasticsearch APIs. I integrated OSRM for routing and deployed the services on AWS with load balancing, automatic scaling and CloudWatch monitoring.

### ChatOps · Self-service deployments

QA engineers could launch isolated test environments directly from Google Chat. I connected chat commands to Docker deployments and used Dnsmasq for local name resolution. That cut **manual deployment effort by 80%** and brought QA cycles down from hours to minutes.

### Tipshare · AI for restaurant training

I integrated the OpenAI API into a Laravel learning platform to generate training content and automate replies. I wrote unit tests for the AI response module and automated deployments with GitLab CI.

## More projects

| Project | What I built |
| --- | --- |
| **Darsgah** | An academy platform where staff track attendance, manage fees and message guardians. |
| **AI Job Search** | A local workflow for comparing roles, tailoring CVs and preparing applications. |
| **Shift-Fish** | The backend for shift scheduling, wage calculations and payroll. |
| **BulkDrop** | Buyer and seller APIs, plus a release pipeline that cut deployment time by **30%**. |
| **[DigitalClock](https://github.com/hamza3055/DigitalClock)** | A public browser clock built with HTML, CSS and JavaScript. |

<details>
<summary><strong>Additional projects and research</strong></summary>

- **StampBox** — Designed the database and backend, integrated payments and shipping, and built email and SMS campaigns with Amazon SES and Twilio.
- **Agentic MVP Stack** — A JavaScript starter for building a service around an AI agent.
- **Job Portal** — A Laravel hiring platform for candidates and hiring managers.
- **Serindiptys** — A Docker setup with separate web, PHP and database services.
- **Wireless Research Lab, UET Peshawar** — Used MATLAB to study underwater wireless sensor networks and contributed to research published in *Sensors*.

</details>

## Backend snippets

### Laravel 13

- **[OpenAI ticket classifier](https://gist.github.com/hamza3055/ccef9e70700096b7f72937d62421682e)** — Request a structured category from the Responses API and flag unusable results for review.
- **[AI response cache](https://gist.github.com/hamza3055/08870b4bbe24d92e50b61c9e959dcf27)** — Use tenant-specific keys and atomic locks to avoid duplicate calls when several workers miss the cache.
- **[Order feed pagination](https://gist.github.com/hamza3055/d4282c3c411fcb49896056c7a4282f2d)** — Page through paid orders using a timestamp and ID cursor, with a matching composite index.

### SQL, PHP and Python

- **[SQL · Find booking gaps](https://gist.github.com/hamza3055/800e49a37962215dd80e3f22bbd2573e)** — Find free time even when one booking sits entirely inside another.
- **[PHP · Query a local day in UTC](https://gist.github.com/hamza3055/42aff461bb7718403c19807bc4e5687e)** — Handle daylight saving changes while keeping the timestamp column indexable.
- **[Python · Find slow API routes](https://gist.github.com/hamza3055/dc897f249c41e5e9ac6c8ca163be221b)** — Rank routes by p95 latency and compare median response times and 5xx rates.

## Tools I use

![PHP, Laravel, MySQL, Redis, Elasticsearch, RabbitMQ, Docker, Kubernetes, AWS, GitHub Actions, GitLab, JavaScript, Vue and Python](https://skillicons.dev/icons?i=php,laravel,mysql,redis,elasticsearch,rabbitmq,docker,kubernetes,aws,githubactions,gitlab,js,vue,python&perline=7)

**Backend & AI** · `PHP 8` `Laravel` `REST APIs` `OpenAI API` `PHPUnit`<br>
**Data & messaging** · `MySQL` `Redis` `Elasticsearch` `RabbitMQ`<br>
**Infrastructure** · `Docker` `Kubernetes` `AWS` `GitHub Actions` `GitLab CI`<br>
**Web & scripting** · `JavaScript` `Vue.js` `Python`

![Most used languages by total bytes of code across public and private repositories](./languages.svg)

## GitHub activity

![Total contributions in the last 12 months](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fgithub-contributions-api.jogruber.de%2Fv4%2Fhamza3055%3Fy%3Dlast&query=%24.total.lastYear&label=Last+12+months&style=for-the-badge&color=64f6ce&labelColor=08182b) **contributions across public and private repositories**

Most of my work is in private repositories. GitHub counts those contributions without showing project names or code.

<p align="center">
  <img width="495" src="https://streak-stats.demolab.com/?user=hamza3055&background=08182B&ring=64F6CE&fire=64F6CE&currStreakLabel=64F6CE&currStreakNum=FFFFFF&sideNums=FFFFFF&sideLabels=BCDAEF&dates=BCDAEF&stroke=358E9E&hide_border=true" alt="Total contributions, current streak and longest streak" />
</p>

![Daily contributions over the last 30 days](./activity.svg)

<details>
<summary>Public repository statistics</summary>

<img width="420" src="https://github-readme-stats-fast.vercel.app/api?username=hamza3055&show_icons=true&hide_rank=true&hide=stars,prs&include_all_commits=true&custom_title=Public%20GitHub%20stats&bg_color=08182b&title_color=64f6ce&icon_color=64f6ce&text_color=bcdaef&hide_border=true&card_width=420" alt="Public GitHub commits, issues and repositories contributed to" />

</details>

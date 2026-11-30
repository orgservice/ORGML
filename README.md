<p align="center">
  <img src="docs/banner-tj.png" alt="ORGML" width="100%">
</p>

<p align="center">
  <b>A fast Telegram Mirror / Leech bot with parallel downloads, auto covers, Video Tools and per-user settings.</b><br>
  <sub>Built on <a href="https://github.com/weebzone/WZML-X">WZML-X</a> · runs on <code>wzgram</code> · made by <a href="https://t.me/imaxprime">IMAX BOTS</a></sub>
</p>

<p align="center">
  <a href="https://t.me/imaxpremiums"><img src="https://img.shields.io/badge/Group-Join-1f6feb?style=flat-square&logo=telegram&logoColor=white&labelColor=0b0f1a"></a>
  <a href="https://t.me/imaxprime"><img src="https://img.shields.io/badge/Updates-IMAX%20BOTS-e5384d?style=flat-square&logo=telegram&logoColor=white&labelColor=0b0f1a"></a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-1f6feb?style=flat-square&logo=python&logoColor=white&labelColor=0b0f1a">
  <img src="https://img.shields.io/github/license/orgservice/ORGML?style=flat-square&labelColor=0b0f1a&color=6b6f99">
</p>

---

## Contents

[Features](#features) · [Install](#install) · [Commands](#commands) · [Args](#args) · [User settings](#user-settings) · [Hyper](#hyper) · [Config variables](#config-variables) · [Credits](#credits)

---

## Features

| | |
|---|---|
| **Fast Telegram downloads** | A premium user session (and optional helper bots) download Telegram files in parallel. See [Hyper](#hyper). |
| **Auto Thumbnail & Cover** | Finds the movie/series poster on TMDB from the file name, in the user's language when it exists, and sets it as thumbnail and as full-quality video cover. |
| **`/cover`** | Reply to a video to send it again with your thumbnail / TMDB poster as cover, without downloading it. |
| **Video Tools `-vt`** | A menu before the task: Rename, Video + Video / Audio / Subtitle, Extract, Remove Stream, Trim, Screenshots, Convert To. Nothing is re-encoded. The owner can add more tools. |
| **Convert & extract audio** | `-cv mp4`, `-ca mp3`, and `-ea` to take the audio out of a video. Videos are remuxed, not re-encoded, when possible. |
| **FFmpeg Cmds** | Save named ffmpeg commands in `/us` and run them with `-ff name`. |
| **Sample & Screenshots** | A short sample clip and screenshots with every leeched video. |
| **DDL hosts** | GoFile and VikingFile (work as guest), PixelDrain, BuzzHeavier, DevUploads, StreamTape. |
| **Rich status** | Optional Telegram Rich messages: Cancel and Select buttons inside every task, confirm before cancel, task overview. |
| **Per-user settings** | Upload destination, transfer mode, caption font, thumbnail layout, rclone, cookies and more in `/us`. |
| **Handy extras** | Telegram link ranges (`/l t.me/c/123/10-25`), Retry button, `/history`, `-sp` split size per task, queue notices. |
| **Themes** | `minimal`. Set with `BOT_THEME`. |

---

## Install

### VPS with Docker Compose (recommended)

## 🚀 Deployment Guide (VPS)

<details>
  <summary><strong>View All Steps  <kbd>Click Here</kbd></strong></summary>

---

## 1. Prerequisites

- **Tutorial Video from A to Z (Latest Video)**
- Special thanks to [Wiszky](https://github.com/vishnoe115)

[![See Video](https://img.shields.io/badge/See%20Video-black?style=for-the-badge&logo=YouTube)](https://youtu.be/xzLOLyKYl54)

---

## 2. Installing Requirements

Clone this repository:

```bash
git clone https://github.com/orgservice/ORGML orgml/ && cd orgml
```

Install Python-3 Python-Pip
    
```
sudo apt install python3 python3-pip
```

Setting up config file:
    
```
cp config_sample.env config.env
```

- Remove the first line saying:

```
_____REMOVE_THIS_LINE_____=True
```

_Fill up rest of the fields. Meaning of each field is discussed below._

**NOTE**: All values must be filled between quotes, even if it's `Int`, `Bool` or `List`.

---

## 3. Build and Run the Docker Image

*Make sure you mount the app folder and install Docker following the official documentation.*

There are two methods to build and run the Docker image:

### 3.1 Using Official Docker Commands

- **Install Docker daemon** (skip if already installed):

  ```bash
  sudo snap install docker
  ```
  
- **Start Docker daemon** (skip if already running):

  ```bash
  sudo dockerd
  ```
  
- **Build the Docker image:**

  ```bash
  sudo docker build . -t orgml
  ```

- **Run the image:**

  ```bash
  sudo docker run -p 80:80 -p 8080:8080 orgml
  ```

- **To stop the running image:**

  First, list running containers:

  ```bash
  sudo docker ps
  ```

  Then, stop the container using its ID:

  ```bash
  sudo docker stop <container_id>
  ```

---

### 3.2 Using docker-compose (Recommended)

**Note:** If you want to use ports other than 80 and 8080 for torrent file selection and rclone serve respectively, update them in [docker-compose.yml](https://github.com/orgservice/KPSML-X/blob/main/docker-compose.yml).

- **Install docker-compose:**

  ```bash
  sudo apt install docker-compose
  ```

- **Build and run the Docker image (or view the current running image):**

  ```bash
  sudo docker-compose up
  ```

- **After editing files (e.g., using nano to edit start.sh), rebuild:**

  ```bash
  sudo docker-compose up --build
  ```

- **To stop the running image:**

  ```bash
  sudo docker-compose stop
  ```

- **To restart the image:**

  ```bash
  sudo docker-compose start
  ```

- **To view the latest logs from the running container (after mounting the folder):**

  ```bash
  docker compose logs -f
  ```

- **Tutorial Video for docker-compose and checking ports:**

  [![See Video](https://img.shields.io/badge/See%20Video-black?style=for-the-badge&logo=YouTube)](https://youtu.be/c8_TU1sPK08)


------

#### Docker Notes

**IMPORTANT NOTES**:

1. Set `BASE_URL_PORT` and `RCLONE_SERVE_PORT` variables to any port you want to use. Default is `80` and `8080` respectively.
2. You should stop the running image before deleting the container and you should delete the container before the image.
3. To delete the container (this will not affect on the image):

```
sudo docker container prune
```

4. To delete te images:

```
sudo docker image prune -a
```

5. Check the number of processing units of your machine with `nproc` cmd and times it by 4, then edit `AsyncIOThreadsCount` in qBittorrent.conf.
    
  </li></ol>
</details>

---

### Enable TCP BBR (The "Secret" Weapon)

<pre><code>sysctl net.ipv4.tcp_congestion_control</code></pre>
<pre><code>sudo bash -c 'echo "net.core.default_qdisc=fq" >> /etc/sysctl.conf'</code></pre>
<pre><code>sudo bash -c 'echo "net.ipv4.tcp_congestion_control=bbr" >> /etc/sysctl.conf'</code></pre>
<pre><code>sudo sysctl -p</code></pre>

##### Verify: Run
<pre><code>sysctl net.ipv4.tcp_congestion_control</code></pre>

##### It should output
<pre><code>net.ipv4.tcp_congestion_control = bbr</code></pre>


- Service accounts, downloads, thumbnails, rclone configs and cookies are kept on the server (`./accounts`, `./downloads`, `./data/`), so a rebuild does not delete them.
- Ports: `8181` (web) and `8282` (torrent selector). Change them with `WEB_PORT` and `TORRENT_PORT`.
- The bot starts again by itself after a server reboot.

> [!NOTE]
> **Updating:** set `UPSTREAM_REPO` and `UPSTREAM_BRANCH` (`main`) in `/bs` or `config.env`, then send `/restart`. New Python packages need a rebuild: `docker compose up -d --build`.

### Not for Heroku

> [!CAUTION]
> **This is not a Heroku repository.** Do not deploy it to Heroku: the app (or the whole account) will be suspended. Use a VPS.

---

## Commands

| Command | What it does |
|---|---|
| `/mirror` `/m` | Mirror to GDrive, RClone or DDL |
| `/leech` `/l` | Leech to Telegram |
| `/qbmirror` `/qbleech` | The same with qBittorrent |
| `/ytdl` `/ytdlleech` | yt-dlp supported sites |
| `/clone` | Copy GDrive / RClone / GDTot / Filepress / GDFlix links |
| `/cover` | Reply to a video to set its cover |
| `/status` `/s` | Tasks · `/status me` or `/status user_id` for one user |
| `/stats` | Server stats |
| `/history` | Your last 10 finished tasks |
| `/us` | User settings |
| `/bs` | Bot settings (owner) |
| `/users` | Overview with Sudo, Authorized and Blacklisted lists (owner and sudo) |
| `/authlist` `/sudolist` | The authorized and the sudo users (owner and sudo) |
| `/cancel` `/cancelall` | Stop tasks. Everyone for their own, owner and sudo for all |
| `/help` | Everything else |

> [!TIP]
> Send any command without a link (`/l`, `/m`, `/ytdl`) to get a button menu that explains every arg, with examples you can copy.

---

## Args

| Arg | What it does |
|---|---|
| `-n name` | New name |
| `-z` `-e` | Zip, extract (`-e` first, then `-z`) |
| `-up ddl` `-up gd` `-up rc` | Upload destination, or `-up name` for one of your Upload Paths |
| `-i 5` `-b` `-m folder` | Multi links, bulk, same folder |
| `-s` | Select files of a torrent |
| `-cv mp4` `-ca mp3` | Convert videos and audios. `-ca mp3 + flac ogg` only those, `-cv mkv - webm flv` all except those |
| `-ea` `-ea m4a` | Extract the audio of videos |
| `-vt` | Video Tools menu |
| `-ff name` | Run one of your FFmpeg Cmds |
| `-sp 1.5GB` | Split size for this task only |
| `-ss 6` `-t link` | Screenshots, custom thumbnail |
| `-ud name` `-c category` | Dump chat, GDrive category |
| `-j` `-d` `-rcf` | Join splits, seed, rclone flags |

---

## User settings

Everyone tunes the bot for themselves with `/us`, no owner needed.

<details>
<summary><b>Leech</b></summary>

- **Transfer Mode**: `Bot`, `User` (premium session) or `Hyper`
- Send as media or document, Leech Splits, Equal Splits, Media Group
- Custom Thumbnail, **Auto Thumbnail** (TMDB), **Thumbnail Layout** (a grid of frames, like `3x3`)
- **Sample Video** (1-30 seconds) and **Screenshots** (1-10)
- Caption, **Caption Font**, Prefix, Suffix, Remname, Metadata
- **Excluded Extensions**: files that are deleted before upload
- **Media Store**: every leeched file gets a Store Link
- Leech Dumps (your own channels)
</details>

<details>
<summary><b>Mirror</b></summary>

- **Upload To**: GDrive, RClone or DDL, for you only
- RClone config, **RClone Path**, **RClone Flags**
- **Upload Paths**: short names for destinations, used with `-up name`
- DDL Servers, User TDs, **Stop Duplicate**
- Prefix, Suffix, Remname
</details>

<details>
<summary><b>Universal</b></summary>

- YT-DLP Options and your own cookies file
- **FFmpeg Cmds**
- User Session (stored encrypted) and **Mega Login**
- Bot PM, MediaInfo, Save Mode
</details>

---

## Hyper

Hyper makes Telegram **downloads** fast. It is on by default (`USE_HYPER`) and each user picks `Transfer Mode` in `/us`.

1. The bot copies the file to your dump chat (`LEECH_LOG_ID`), so every client can read it.
2. Your **user session** downloads it from there. With `HELPER_TOKENS` or `HELPER_STRINGS` the helpers join in and each takes a part of the file.
3. The copy in the dump chat is deleted when the download is done, and the task goes on as usual.

Uploads do not use helpers: with a premium user session they are sent through it.

**Setup:** set `LEECH_LOG_ID`, add `USER_SESSION_STRING`, and make the user session a member of the dump chat (the bot invites it itself if it has the right to invite users). Helpers are optional: make helper bots **admins** and helper users **members** of the dump chat. If anything fails, the bot downloads normally.

---

## Config variables

All variables can be edited live from `/bs` → Config Variables.

<details>
<summary><b>Main variables</b></summary>

| Variable | Description |
|---|---|
| `BOT_TOKEN` `OWNER_ID` `TELEGRAM_API` `TELEGRAM_HASH` | Required |
| `DATABASE_URL` | MongoDB, keeps settings across restarts |
| `USER_SESSION_STRING` | Premium session: 4GB uploads and fast downloads |
| `LEECH_LOG_ID` | Dump chat for leeched files, needed for Hyper |
| `USE_HYPER` `HELPER_TOKENS` `HELPER_STRINGS` | Hyper |
| `HYPER_THREADS` `HYPER_CHUNK` `HYPER_PIPELINE` | Hyper tuning, leave empty for auto |
| `TMDB_ACCESS_TOKEN` | Auto Thumbnail and `/cover` posters |
| `DEFAULT_UPLOAD` | `gd`, `rc` or `ddl` (each user can pick their own) |
| `RICH_MESSAGES` | Rich status with buttons inside the text |
| `PM_ACCESS` | Everyone can use the bot in private chat |
| `VT_CUSTOM_CMDS` | Extra Video Tools buttons, `name: ffmpeg args` per line |
| `DISABLE_FF_MODE` | Hide FFmpeg Cmds from users |
| `CAP_FONT` | Default caption font (`b`, `i`, `u`, `s`, `code`, `spoiler`) |
| `BOT_THEME` | `minimal` |
| `UPSTREAM_REPO` `UPSTREAM_BRANCH` | Where `/restart` updates from |

</details>

---

## Credits

ORGML is a fork of [WZML-X](https://github.com/weebzone/WZML-X), which is based on [mirror-leech-telegram-bot](https://github.com/anasty17/mirror-leech-telegram-bot). Some features were ported from WZML-X `wzv3`.
Licensed under **GPL-3.0**.

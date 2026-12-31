<p align="center">
  <img src="assets/banner.webp" alt="Lith: rank every lift. A gym app for iPhone and Android by ORVC Studios" width="100%">
</p>

<p align="center">
  <b>A gym tracker that gives every muscle a medal.</b><br>
  Log your sets and climb from Iron to Legend, based on how strong you are for your bodyweight.
</p>

<p align="center">
  <a href="https://lithgym.app/">lithgym.app</a> &nbsp;·&nbsp;
  <a href="https://forms.gle/43PGbQ8vz43NjzZJ8">Test Lith 2.0</a> &nbsp;·&nbsp;
  <a href="CHANGELOG.md">Changelog</a> &nbsp;·&nbsp;
  <a href="SUPPORT.md">Support and FAQ</a> &nbsp;·&nbsp;
  <a href="https://lithgym.app/privacy.html">Privacy</a> &nbsp;·&nbsp;
  <a href="SECURITY.md">Security</a>
</p>

> [!NOTE]
> **Lith is in closed testing** on iPhone and Android, and isn't in the App Store or Google Play yet. This repository holds the changelog, the website and the public documents. The app's source code is private.

Latest version: <!-- gen:latest -->[v1.8.4](updates/v1.8.4.md)<!-- /gen -->

<!-- gen:numbers -->

<img src="assets/numbers.png" width="100%" alt="86 exercises, 11 muscle groups, 8 medal tiers, 17,000+ foods, 175 meal dishes">

<!-- /gen -->

## What it does

<img src="assets/anim/ranks.webp" align="right" width="30%" alt="Animation: the Ranks screen with a Silver III medal, then scrolling down to the muscle medals and the body map">
<br>
<img src="assets/h/ranks.png" width="62%" alt="Every muscle gets a medal">

Your best lifts, compared with your bodyweight. Every muscle gets its own medal, plus an overall rank.

<br clear="all">
<br>

<img src="assets/anim/log-pr.webp" align="left" width="30%" alt="Animation: logging a squat set, then the New PR banner and a Quads rank-up">
<br>
<img src="assets/h/pr.png" width="62%" alt="Hit a PR, see it">

Log a set. Beat your best and a New PR banner drops in, with a rank-up if you earned one. Achievements, a weekly report and a card to share.

<br clear="all">
<br>

<img src="assets/anim/plan-change.webp" align="right" width="30%" alt="Animation: the Plan screen, the Change this day sheet, picking Upper, and the week re-planning">
<br>
<img src="assets/h/plan.png" width="62%" alt="A plan that adapts">

A weekly split from your gym's equipment, with weight and reps for every exercise. Swap an exercise when a machine is taken, adapt the workout to another gym, or ease back in after being sick.

<br clear="all">
<br>

<img src="assets/phones/body.png" align="left" width="30%" alt="The body map in medal colours, with achievements and the leaderboard">
<br>
<img src="assets/h/body.png" width="62%" alt="A body map in medal colours">

A statue whose muscles light up in their medal colours as you train them this week. The leaderboard is optional.

<br clear="all">
<br>

<img src="assets/phones/food.png" align="right" width="30%" alt="The Food screen: calories, macros and a describe-your-meal box">
<br>
<img src="assets/h/food.png" width="62%" alt="Food, described">

Type "kebab with fries" and get every ingredient with grams and macros. Branded foods, barcodes and photo recognition that runs on the phone.

<br clear="all">
<br>

**Train with friends.** Add workout buddies with a 6-letter code, or share a 4-digit code and see each other's sets, rest timers and PRs live.

## How ranks work

<img src="assets/how-ranks-work.png" width="100%" alt="Diagram: your sets become an estimated one-rep max, which is compared with strength standards for your bodyweight, sex and age and turned into a medal. Every muscle is ranked on its own and the overall rank is the average.">

<img src="assets/medal-ladder.png" width="100%" alt="The eight tiers: Iron, Bronze, Silver, Gold, Platinum, Diamond, Master and Legend">

## Private by design

- No ads, no tracking, nothing sold. We don't run any analytics.
- Workouts and food live on your phone. The backup in your account is stored in the EU.
- The leaderboard, buddies and data sharing are off until you turn them on, and turning one off deletes that data from the server.
- You can export your data or delete your account inside the app.

Read the [privacy policy](https://lithgym.app/privacy.html) and the [terms of use](https://lithgym.app/terms.html). Found a security problem? See [SECURITY.md](SECURITY.md).

## Versions

<!-- gen:versions-md -->

| Version | Released | What changed |
|---|---|---|
| [1.8.4](updates/v1.8.4.md) | 28 Dec 2026 | **Bug fix.** Sets taken to failure now say "To failure". One label was still in Slovak. |
| [1.8.2](updates/v1.8.2.md) | 26 Dec 2026 | **Bug fixes.** Edit each set. Different weight or reps in one exercise? Tap "Edit each set" when logging and type them in, Fix a set during the workout. Logged sets show under each exercise. Tap one to change it, An exercise you already swapped no longer comes back in your next workout. |
| [1.8.1](updates/v1.8.1.md) | 26 Dec 2026 | **Privacy and safety.** All privacy choices in one place, a safer cloud backup, training reminders and photos in feedback. |
| [1.8.0](updates/v1.8.0.md) | 25 Dec 2026 | **Workouts that fit the day.** Swap exercises mid-workout, adapt to another gym, sets to failure, warm-up exercises and a comeback planner. |
| [1.7.1](updates/v1.7.1.md) | 22 Dec 2026 | **Train with friends, come back stronger.** Workout buddies, Train together, a comeback plan after being sick and in-app updates on Android. |

<!-- /gen -->

Older versions are in the [changelog](CHANGELOG.md).

## Roadmap

These are plans, not promises.

- Lith 2.0 with cardio
- Add your gym, so your plan matches its equipment
- Public release on Google Play
- Apple Watch app
- More languages, including Slovak

## Get help or get involved

- [Report a bug or suggest an idea](https://github.com/abojklo/lith/issues/new/choose)
- [Support and FAQ](SUPPORT.md)
- [Sign up to test Lith 2.0](https://forms.gle/43PGbQ8vz43NjzZJ8)
- Anything private: [info@lithgym.app](mailto:info@lithgym.app)
- Follow along: [TikTok](https://www.tiktok.com/@lithapp) · [Instagram](https://www.instagram.com/lith.gym/)

## Built with

Swift and SwiftUI on iPhone, Kotlin and Jetpack Compose on Android, and Supabase (Postgres) in the EU for accounts and backups. Data, fonts and libraries from others are credited in [THIRD_PARTY.md](THIRD_PARTY.md).

---

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/orvc-dark-mode.png">
    <img src="assets/orvc-light-mode.png" alt="ORVC Studios" width="150">
  </picture>
  <br>
  <sub>Made by ORVC Studios in Slovakia · <a href="https://github.com/abojklo">Oliver Oravec</a> · <a href="LICENSE.md">Copyright</a></sub>
</p>

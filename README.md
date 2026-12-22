<p align="center">
  <img src="assets/banner-pixel-v4.png" alt="Lith: versions and updates, a gym app by ORVC Studios" width="100%">
</p>

<p align="center">
  <a href="updates/v1.7.0.md"><img src="https://img.shields.io/badge/Latest-v1.7.0-111111?style=for-the-badge" alt="Latest: v1.7.0"></a>
  <img src="https://img.shields.io/badge/iPhone-Swift-F05138?style=for-the-badge&logo=swift&logoColor=white" alt="iPhone app in Swift">
  <img src="https://img.shields.io/badge/Android-Kotlin-7F52FF?style=for-the-badge&logo=kotlin&logoColor=white" alt="Android app in Kotlin">
  <img src="https://img.shields.io/badge/Status-Testing-E8B030?style=for-the-badge" alt="Status: testing">
</p>

<p align="center">
  <sub>AN APP BY</sub><br>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/orvc-dark-mode.png">
    <img src="assets/orvc-light-mode.png" alt="ORVC Studios" width="170">
  </picture>
</p>

**Lith** (formerly IronRank) is a gym tracker by **ORVC Studios** that gives every lift a rank. Log your sets and each muscle group
climbs from Iron to Bronze, Silver, Gold and beyond, based on how strong you are for your bodyweight. The app plans
your next workout, picks the weights, and keeps track of what you eat.

This repo is Lith's public changelog: every version and what changed in it. The app's code stays private.
Lith is in testing with a few friends, on iPhone and Android.

## 📜 Versions

| Version | Released | Highlights |
|---|---|---|
| [v1.7.0](updates/v1.7.0.md) | 22 Dec 2026 | Personal records, achievements, share card, weekly report, smarter progression, faster food |
| [v1.6.1](updates/v1.6.1.md) | 22 Dec 2026 | Update prompts and announcements inside the app |
| [v1.6.0](updates/v1.6.0.md) | 21 Dec 2026 | Accounts and cloud backup across iPhone and Android, glutes, 10 new exercises |
| [v1.5.2](updates/v1.5.2.md) | 20 Dec 2026 | Weighted back extensions; workload counts every exercise |
| [v1.5.1](updates/v1.5.1.md) | 20 Dec 2026 | Fixes: Food summary on bigger text, sizes in Build a meal |
| [v1.5](updates/v1.5.md) | 20 Dec 2026 | Build a meal from its ingredients, 12,500 foods, simpler search |
| [v1.4](updates/v1.4.md) | 20 Dec 2026 | Renamed to Lith; edit sets, reps, weights and exercises; see what a plan change does to your body |
| [v1.3](updates/v1.3.md) | 20 Dec 2026 | Food photos also recognise fruit and vegetables, and learn from what you pick |
| [v1.2](updates/v1.2.md) | 20 Dec 2026 | Food photo recognition on Android, a Food intro, the workout button in the middle |
| [v1.1](updates/v1.1.md) | 20 Dec 2026 | The Food update: 7,300 foods, barcodes, goals that learn your real burn, rest timer |
| [v1.0](updates/v1.0.md) | 19 Dec 2026 | First test build: ranks, the plan, logging, the body map, calendar and charts |

## 🏋️ What's in the app

- **Ranks:** every muscle group gets a rank from its best lifts compared with your bodyweight, and an overall rank
  from all of them. Rank-ups get a medal moment.
- **The plan:** a weekly split (push/pull/legs, upper/lower or full body) built from your gym's equipment, with the
  weight and reps for every exercise. Skipped exercises move to a later day that fits them.
- **Logging:** big exercise animations, quick set logging, a workout timer and a rest timer.
- **The body map:** a marble statue whose muscles light up as you train them this week.
- **Progress:** a calendar of every workout (plan a workout on any free day) and monthly charts per muscle.
- **Food:** 12,500 foods with plain names, a meal builder (type the ingredients, get the macros), packaged products
  online, barcode scanning, food photo recognition, and calorie and protein goals for losing
  fat, staying the same or building muscle, which adjust to your own body as you log.
- **Private by design:** no ads and no tracking. Your data lives on your phone with a private backup on your account (EU servers).

## 📱 Screenshots

<p align="center">
  <img src="assets/screenshots/ranks.jpg" width="24%" alt="Ranks: Gold III and the muscles trained this week">
  <img src="assets/screenshots/plan.jpg" width="24%" alt="The plan: Upper A with weights and reps for every exercise">
  <img src="assets/screenshots/swap.jpg" width="24%" alt="Change an exercise: sets, reps, weight, or swap it for Lith's best picks">
  <img src="assets/screenshots/what-changes.jpg" width="24%" alt="What your new plan does to your body">
  <img src="assets/screenshots/build-a-meal.jpg" width="24%" alt="Build a meal from its ingredients">
  <img src="assets/screenshots/search.jpg" width="24%" alt="Food search showing the best match">
  <img src="assets/screenshots/food.jpg" width="24%" alt="The Food tab with today's calories and macros">
  <img src="assets/screenshots/charts.jpg" width="24%" alt="Progress: monthly charts">
</p>

<p align="center"><sub>Lith 1.5 on Android, with a made-up demo lifter.</sub></p>

## 🛠️ Built with

SwiftUI and SwiftData on iPhone, Kotlin and Jetpack Compose on Android. Food data from USDA FoodData Central (public
domain) and Open Food Facts (Open Database License). Food photos are recognised on the phone with Apple's Vision on
iPhone and Google's open AIY Food and MobileNet models (Apache 2.0) on Android.

---

Made by **ORVC Studios** (Oliver Oravec) · [LinkedIn](https://www.linkedin.com/in/oliver-oravec/) ·
[Grow a Cloud](https://github.com/abojklo/grow-a-cloud)

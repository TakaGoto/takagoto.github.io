---
layout: post
title: "Mobile Farm Part 2: What the Simulator Didn't Catch"
seo_title: "Testing iOS Apps on a Real iPhone: What the Simulator Misses"
date: 2026-12-31 12:02:00 +0000
author: Taka Goto
series: mobile-farm
categories: [ai, mobile, development]
tags: [ai, claude-code, ios, app-store, testing, harness]
description: "Every test passed and every screen looked right in the simulator. Then I put the app on my phone and found problems in minutes."
image: /assets/img/og/mobile-farm-part-2-what-the-simulator-didnt-catch.jpg
---

[Divebell](/divebell/) was the first app from my mobile farm that I wanted to release. All the tests passed, and every screen looked right in the simulator. Then I put it on my phone through TestFlight, and I was finding problems within minutes.

## I couldn't hear the music

My phone was on silent, and the app was respecting that. I guess that's technically correct, but other apps like TikTok still play sound as long as the volume is up, so I expected the music to play too.

The app did exactly what the spec said. A reviewer agent even confirmed it, because it was only comparing the code to the spec. The simulator doesn't have a silent switch either.

## The water was black

In Divebell you're in a small submersible going down a reef. On my phone, the open water showed up as black rectangles. It turned out the code that draws the reef was dividing by zero. For some reason the simulator still drew it correctly, so all 47 screens looked fine.

I also noticed the fish were jerking up and down about once a second. The tests only looked at a frame or two at a time, so they never saw the fish actually move.

## The name was taken

The harness searched the App Store and the trademarks and said the name was clear. It went ahead and made the icon, the legal pages and the store listing with that name. Then when it was time to create the app with Apple, the name was already being used.

It looks like someone can hold a name without releasing anything, and you can't see that from a search. In the store it's called "Divebell: Focus Timer" because of that. The harness now tries to reserve the name at the beginning instead of the end.

## It was tested against a fake Apple

The harness has its own tool that talks to App Store Connect. It was tested against a fake version of Apple's API. All 100 tests passed, but in the first hour with the real one it got five things wrong.

The fake was only a guess of how Apple works, so the tests were kind of just agreeing with that guess. These days the harness tries the real thing early. Whenever Apple does something different, the fake gets updated.

## You could pay and get nothing

The paid version gives you more places to explore. The way it was first built, you could pay for it and still see three locked tiles until you had focused for about 23 hours.

Two of the review agents caught that before the release. There's a step for it now that goes through every purchase as a new user and makes sure you get something within a minute of paying.

## I want the demo on my phone

After that I wanted to test every demo on my physical phone instead of a simulator. One of the next apps crashed within minutes, and I was only navigating between dates. My phone was on a newer version of iOS than the simulator, so the checks on my Mac couldn't have caught it.

Divebell went live on December 8, and three more apps were out by December 14.

By then there was a lot of AI in the harness checking other AI. Part 3 is about whether those checks are any good.

---
layout: post
title: "Mobile Farm Part 2: What the Simulator Didn't Catch"
date: 2026-12-31 12:02:00 +0000
author: Taka Goto
series: mobile-farm
categories: [ai, mobile, development]
tags: [ai, claude-code, ios, app-store, testing, harness]
description: "Every test passed and every screen looked right in the simulator. Then I put the app on my phone and found problems in minutes."
---

[Divebell](/divebell/) was the first app from my mobile farm that I actually wanted to release. Every test passed, and every screen looked right in the simulator. Then I put it on my phone through TestFlight and started finding problems within minutes.

## There was no music

My phone was on silent, and the app respected that. Technically that's correct. But TikTok plays sound when my phone is on silent, so I expected the same from music I had picked myself.

The spec said to follow the silent switch. The code matched the spec, and a reviewer confirmed that it matched. Nobody asked if the spec was right. The simulator doesn't have a silent switch either, so nothing looked wrong.

## The water was black

Divebell has a small submersible going down a reef. On my phone, the open water around the rocks showed up as black rectangles. It was a division by zero in the code that draws the reef wall. The simulator let it slide, and my iPhone didn't.

The fish were also jerking up and down once a second. The checks only looked at a frame or two at a time, so none of them ever saw the fish move.

## The name was taken

The harness had searched the App Store and the trademarks, and it said the name was clear. So it made the icon, the legal pages and the store listing. When it finally went to create the app with Apple, Apple said the name was already being used.

Somebody can hold a name without releasing anything, and you can't see that from a search. That's why it's called "Divebell: Focus Timer" in the store. Now the harness tries to reserve the name at the start, before anything gets built around it.

## It passed against a fake Apple

The harness has its own tool for App Store Connect, and its tests ran against a fake version of Apple's API. All 100 of them passed. In the first hour with the real one, it got five things wrong.

The tests only proved that the tool agreed with its own guess of how Apple works. Now the first real call happens early, and every surprise gets added to the fake.

## Paying got you nothing

This is the one that worried me the most. The paid version comes with more places to explore. The way it was first built, you could pay and still see three locked tiles until you had focused for about 23 hours.

Two review agents caught it before the release. Now a reviewer goes through every purchase from a fresh install and asks what's different on the screen one minute after paying.

## My phone comes first now

After Divebell, demos started going straight to my phone. One of the next ones crashed within minutes, just from switching between days. My iPhone was on a newer iOS than the simulator, so none of the checks on my Mac could have caught it. I'd rather find that in the demo than after the release.

Divebell went live on December 8, and three more apps were out by December 14.

By then the harness had a lot of AI checking other AI, and I started wondering which of those checks were any good. That's Part 3.

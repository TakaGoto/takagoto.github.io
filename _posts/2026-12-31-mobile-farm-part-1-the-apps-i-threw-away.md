---
layout: post
title: "Mobile Farm Part 1: The Apps I Threw Away"
seo_title: "Building iOS Apps With Claude Code: 4 Apps That Never Shipped"
date: 2026-12-31 12:01:00 +0000
author: Taka Goto
series: mobile-farm
categories: [ai, mobile, development]
tags: [ai, claude-code, ios, app-store, agents, harness]
description: "The first four apps out of my iOS harness never shipped. Here's what each one taught me, and why my design rules kept backfiring."
image: /assets/img/og/mobile-farm-part-1-the-apps-i-threw-away.jpg
---

I already wrote about [how my mobile farm harness works](/blog/i-built-a-harness-that-releases-ios-apps/). I give it an app idea, and it takes it all the way to the App Store. This series is about how it got there. The first few weeks were rough.

The harness keeps a record of every run, including what I said about it word for word. Most of this comes from going back through that.

## The first app looked old

I pushed the first version on October 30, and it built its first app the same day. It was a quoting app for car detailers. On paper it did really well. 115 agents worked on it, all 549 tests passed and it had 97% test coverage.

But when I opened it, the design looked old and outdated, so I deleted it two days later. The tests were only checking if the app worked, and nothing was checking if it looked good.

## So I gave it rules

The second app wasn't much better. My feedback was "most of the design looks boring, typical and using most of iOS core design which are basic." It also got stuck until I typed "go ahead continue", so I still had to babysit it.

Every time I complained about something, the harness turned it into a rule. On the third app I said the screens felt dense in text, so it started counting words and got the average screen from 90 words down to 53. Then I looked at it again and I basically saw two colors, white and purple. Everything was a square.

The other problem was that it ran 623 tests before I even saw a screen running. I don't think tests are necessary until I've seen the design, so now it builds a demo with fake data first and the tests come after that.

## Then the rules backfired

By the fourth app, "I see two colors" had turned into "use at least three color families", and "everything is a square" had turned into "use at least three shapes". It drew three designs from those rules and I didn't like any of them. I told it we might have to restart, because it looked like it was going in the wrong direction.

This time it didn't add more rules. It showed me twelve real iPhone apps on one page and asked which ones I'd be happy to ship the look of. I answered that in one message. I liked Bear the most in every aspect, and I also liked how clean Copilot Money is. The next designs were based on those apps and they were much better.

What's kind of funny is that Bear is mostly dark text on paper with one accent color, so it would have failed the rules that came from my own feedback.

## What I kept

None of those four apps shipped. They were only trial runs, and the harness is what I was actually building. They left me with 68 lessons, and these are some of the bigger ones:

- Show me something running before you spend time testing it.
- Show me a few designs next to each other so I can compare them.
- If I don't like a design, show me real apps and ask which ones I like, instead of writing another rule.

The next app was a focus timer. It drew three designs, and I really liked the one in the middle.

<div class="post-compare post-compare--three">
  <figure><img src="/assets/img/harness/divebell-a.jpg" alt="Direction A: a red train crossing a countryside above a focus timer" loading="lazy"></figure>
  <figure><img src="/assets/img/harness/divebell-b.jpg" alt="Direction B: a small submersible going down a reef above a focus timer" loading="lazy"></figure>
  <figure><img src="/assets/img/harness/divebell-c.jpg" alt="Direction C: a night sky with a constellation above a focus timer" loading="lazy"></figure>
</div>

That one became [Divebell](/divebell/), and it was the first app from the farm to make it to the App Store. Part 2 is about what happened when I tried it on my phone.

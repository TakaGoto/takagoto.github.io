---
layout: post
title: "Mobile Farm Part 1: The Apps I Threw Away"
date: 2026-12-31 12:01:00 +0000
author: Taka Goto
series: mobile-farm
categories: [ai, mobile, development]
tags: [ai, claude-code, ios, app-store, agents, harness]
description: "The first four apps out of my iOS harness never shipped. Here's what each one taught me, and why my design rules kept backfiring."
---

I already wrote about [how my mobile farm harness works](/blog/i-built-a-harness-that-releases-ios-apps/). I give it an app idea, and it takes it all the way to the App Store. This series is about how it got there, because the first few weeks were pretty rough.

The harness keeps a record of every run, including what I said about it, word for word. So I went back and read all of it.

## The first app looked old

I pushed the first version on October 30, and it built its first app the same day, a quoting app for car detailers.

On paper it was great. 115 agents worked on it, all 549 tests passed and the test coverage was 97%. Then I opened it, and the design looked old and outdated. I deleted it two days later.

Tests can tell you an app works. They can't tell you if anybody would want to look at it.

## So I gave it rules

My feedback on the second app was "most of the design looks boring, typical and using most of iOS core design which are basic." It also got stuck until I typed "go ahead continue", so I had to babysit it.

Every time I complained, the harness turned it into a rule. On the third app I said the screens felt dense in text, so it started counting words and got the average screen from 90 down to 53. Then I looked again, and all I saw was white and purple, and everything was a square.

It had also run 623 tests before I saw a single screen running. That changed the order of the whole harness. Now it builds a demo with fake data first, and the tests come after.

## Then the rules backfired

For the fourth app, "I see two colors" had become "use at least three color families". "Everything is a square" had become "use at least three shapes". It drew three designs from those rules, and I rejected all of them.

So we started over. Instead of more rules, it showed me twelve real iPhone apps on one page and asked one question: which of these would you be happy to ship the look of?

I answered in one message. The Bear notes app was my obvious number one. The next designs were drawn from the apps I picked, and they were much better.

The funny part is that Bear is mostly dark text on paper with one accent color. It would have failed the rules my own feedback had turned into.

## What I kept

None of those four apps shipped. They were always trial runs, and the harness was the thing I was building. They left me with 68 lessons, and these are the ones I think about the most:

- Show me something running before you test it.
- Show me a few designs next to each other. Don't describe them.
- If I don't like a design, don't write another rule. Show me real apps and ask which one I like.

The next app was a focus timer. It drew three directions, and I liked the middle one right away.

<div class="post-compare post-compare--three">
  <figure><img src="/assets/img/harness/divebell-a.jpg" alt="Direction A: a red train crossing a countryside above a focus timer" loading="lazy"></figure>
  <figure><img src="/assets/img/harness/divebell-b.jpg" alt="Direction B: a small submersible going down a reef above a focus timer" loading="lazy"></figure>
  <figure><img src="/assets/img/harness/divebell-c.jpg" alt="Direction C: a night sky with a constellation above a focus timer" loading="lazy"></figure>
</div>

That one became [Divebell](/divebell/), the first app from the farm to reach the App Store. Part 2 is about what happened when I put it on my phone.

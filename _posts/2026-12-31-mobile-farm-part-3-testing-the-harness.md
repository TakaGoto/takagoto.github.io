---
layout: post
title: "Mobile Farm Part 3: Testing the Harness Itself"
seo_title: "AI Evals: Testing the AI Judges in My iOS Harness"
date: 2026-12-31 12:03:00 +0000
author: Taka Goto
series: mobile-farm
categories: [ai, mobile, development]
tags: [ai, claude-code, agents, evals, testing, harness]
description: "My iOS harness is full of AI judges, AI reviewers and pretend users. I tested them too, and some of them were no better than a coin flip."
image: /assets/img/og/mobile-farm-part-3-testing-the-harness.jpg
---

The harness has AI judges, AI reviewers and even pretend users, and all of them cost tokens. I wanted to know if they were actually helping.

## Can it pick a design for me?

Every run draws three designs and I pick one. After a while I didn't want to be part of that anymore, so I turned it off and let an AI judge pick instead.

The judge was also tested on 14 pairs of designs where I had already picked one. It agreed with me 48% of the time. That's basically a coin flip.

These are the three designs for [Kneelbloom](/kneelbloom/). The judge picked the first one. I did too, but then I changed my mind because I actually liked the second one better.

<div class="post-compare post-compare--three">
  <figure><img src="/assets/img/harness/kneelbloom-a.jpg" alt="Direction A: a colorful garden on a sunny yellow and green background" loading="lazy"></figure>
  <figure><img src="/assets/img/harness/kneelbloom-b.jpg" alt="Direction B: an ink drawing of a garden on paper" loading="lazy"></figure>
  <figure><img src="/assets/img/harness/kneelbloom-c.jpg" alt="Direction C: a garden at dusk on a purple sky" loading="lazy"></figure>
</div>

Then there was [Lockin TCG](/lockintcg/), where the design was picked without me. I ended up replacing the look three times, and the last time was after 78 screens were already drawn. I'm back to picking them myself. It only takes about a minute anyway.

## Can a stranger tell what the app does?

[Market Baker](/marketbaker/) used to be called Market Batch. When I saw the demo I asked why it was called that, because it didn't sound anything like an app for bakeries.

Now there are five AI readers that only see the name and guess what the app is for. With Market Batch, at most two of the five guessed baking, but with Market Baker all five got it every time. It also says nobody can tell what [ShardCraft](/shardcraft/) is, but I came up with that one and I'm keeping it.

## Do pretend users help?

I had three AI testers use Divebell, each one pretending to be a different type of person. They came back with six serious complaints. Two of them were real, one was kind of half right, and the other three were because of bugs in the test setup.

The two real ones were about something a person would want to do and couldn't. The normal tests don't look for that. For example, there was no way to do a few rounds in a row. I'm still not sure if they're worth the tokens though, so I want to see how they do on another run.

## Does another round of fixes help?

Most of the time it does, but one in five illustrations ended up worse than the first version. The grades didn't show it either. In one trial the pictures got a 7 every round, even though they ended up worse than where they started.

It compares the old picture with the new one now, and keeps whichever is better.

## Can you get something past it?

When the harness got its safety checks for kids' apps, all 88 of their tests passed. Then three agents were told to try to get something bad past them. They found 87 problems, and 28 of them were serious.

The problem was that the tests mostly made sure good things pass, and hardly any of them made sure bad things fail. For every new check, another agent has to try to break it first.

## Where it's at now

There have been 18 runs so far, and they left behind 628 lessons. 349 of those are already in the harness and 238 are still open.

One thing it's still not good at is games. I think games are something I want to do, but it'll take some time, so maybe that's Part 4.

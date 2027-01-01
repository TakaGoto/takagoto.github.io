---
layout: post
title: "Mobile Farm Part 3: Testing the Harness Itself"
date: 2026-12-31 12:03:00 +0000
author: Taka Goto
series: mobile-farm
categories: [ai, mobile, development]
tags: [ai, claude-code, agents, evals, testing, harness]
description: "My iOS harness is full of AI judges, AI reviewers and pretend users. I tested them too, and some of them were no better than a coin flip."
---

Once the apps were going out, I wanted to know which parts of the harness were actually helping. It has AI judges, AI reviewers and even pretend users, and they all cost tokens. So I started testing them too.

## Can it pick a design for me?

Every run draws three designs, and I pick one. After a while I didn't want to be part of that anymore, so I turned it off and let an AI judge pick.

Then I tested the judge on 14 pairs of designs where I already knew my answer. It agreed with me 48% of the time, which is basically a coin flip.

Here are the three for [Kneelbloom](/kneelbloom/). I picked the first one, then changed my mind to the second. The judge liked the first one better.

<div class="post-compare post-compare--three">
  <figure><img src="/assets/img/harness/kneelbloom-a.jpg" alt="Direction A: a colorful garden on a sunny yellow and green background" loading="lazy"></figure>
  <figure><img src="/assets/img/harness/kneelbloom-b.jpg" alt="Direction B: an ink drawing of a garden on paper" loading="lazy"></figure>
  <figure><img src="/assets/img/harness/kneelbloom-c.jpg" alt="Direction C: a garden at dusk on a purple sky" loading="lazy"></figure>
</div>

On [Lockin TCG](/lockintcg/), which ran with my pick turned off, I ended up replacing the look three times. The last time was after 78 screens were already drawn. I'm picking them myself again.

## Can a stranger tell what the app is?

[Market Baker](/marketbaker/) was called Market Batch until I saw the demo and asked why, because it didn't sound anything like an app for bakers.

Now five AI readers see only the name and guess what the app is for. With Market Batch, no more than two of the five ever guessed baking. With Market Baker all five did, every time.

It also says nobody can tell what [ShardCraft](/shardcraft/) is. I'm keeping that name anyway.

## Do pretend users help?

I had three AI testers use Divebell, each playing a different kind of person. Out of six serious complaints, two were real, one was half right, and three were bugs in my testing setup.

I still think it's worth it. The two real ones were about things people would try to do and couldn't, and none of my tests were looking for that.

## Does another round of fixes help?

Mostly, but one in five illustrations shipped worse than its first version, and the grades never showed it. In one trial the grade was a 7 every round, and the pictures still ended up worse than where they started.

So now it puts the old and new pictures next to each other and keeps the better one.

## Try to cheat it

When I added safety checks for kids' apps, all 88 of their tests passed. Then three agents were told to get bad things past them. They found 87 problems, and 28 were serious.

The tests had checked that good things pass. Hardly any checked that bad things fail. Now somebody has to try to break a new check before I trust it.

## Where it is now

So far 18 runs have left behind 628 lessons. 349 of them are built into the harness, and 238 are still open.

It's also still pretty bad at making games. I think that's Part 4.

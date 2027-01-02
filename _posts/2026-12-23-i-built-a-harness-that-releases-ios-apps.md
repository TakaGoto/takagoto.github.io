---
layout: post
title: "I Built a Harness That Releases iOS Apps"
seo_title: "How I Build and Release iOS Apps With Claude Code"
date: 2026-12-23
author: Taka Goto
categories: [ai, mobile, development]
tags: [ai, claude-code, ios, app-store, agents, harness]
description: "One app idea goes in and a native iOS app comes out, submitted to the App Store. Here's how the harness works and what I had to fix on design, tokens and time."
image: /assets/img/og/i-built-a-harness-that-releases-ios-apps.jpg
---

I gave a talk recently on a harness I've been building. I give it an app idea, and it takes that idea all the way to a submission on the App Store. This is the written version of that talk.

Now you might be thinking that's not a big deal, you can build an app with one prompt. That's probably true. I know someone who built a game app that way super easily. But I'm talking about releasing the app to the public, in the App Store, and that takes a lot more effort than the code.

You need a name nobody else owns, a logo, screenshots, recordings, a privacy policy, terms, a support page, accessibility checks, and a lot of forms in App Store Connect. Then you have to get through Apple's review.

So at the end of October I started building a harness to do all of it. Today six of its apps are live: [Divebell](https://apps.apple.com/us/app/divebell-focus-timer/id6844203323), [Mopsmash](https://apps.apple.com/us/app/mopsmash/id6844599413), [Kneelbloom](https://apps.apple.com/us/app/kneelbloom/id6845112108), [Lightsby](https://apps.apple.com/us/app/lightsby-bedtime-reminder/id6846332781), [Market Baker](https://apps.apple.com/us/app/market-baker/id6847461976) and [Purlstead](https://apps.apple.com/us/app/purlstead/id6849762610). Two more are waiting for review.

## What I think a harness is

This is my own definition. A harness gives you a consistent, high quality output based on a patterned input. The input has to be consistent too, so every run starts from the same kind of brief and answers the same questions.

I think the value comes from the steps that aren't writing the codebase, like research, branding, design, screenshots and testing. A lot of it is integration. Mine has to work with Xcode, simulators, CI, Apple's API, the App Store Connect website, this blog and a browser.

It also remembers the laundry list of things to do:

- Make the app accessible, with VoiceOver labels, enough contrast and support for the largest text size
- Handle every screen size, from the iPhone SE to the iPhone Duo, open and closed
- Write the privacy, terms and support pages and deploy them to this blog
- Work out what data the app collects from the code, then have a second agent audit the answer
- Fill in the App Store Connect forms that Apple has no API for, using Claude in Chrome
- Check for things Apple has rejected me for, like the word "free" in a screenshot caption

Without a harness, you could ask a model to build an app and it might do a lot of these. But will it do all of them every time? That consistency is what I built the harness for.

## The long list

There are 27 steps in seven stages. It's too long to go through each one, so here's the high level version:

| Stage | What happens |
|---|---|
| Opening | Finds a name, researches competitors and their reviews, draws three design directions |
| Creative | Builds the design system, every screen, the logo and the illustrations |
| Experience | Decides how the app behaves, plus onboarding and things like widgets |
| Demo | Plans the build, writes the app and puts it on my phone through TestFlight |
| Harden and review | Runs UI tests, four code reviewers and an App Store audit |
| Store | Writes the listing and legal pages, takes the screenshots, lists what's left for me |
| Launch | Makes the launch kit, video clips and marketing accounts |

Only 3 of the 27 steps write code: the build, the tests and the review fixes. In the run I measured for the talk, those three used about half the tokens. Models are already good at that part. The harness is there for the other 24.

I try the demo on my phone while the run keeps going, and I read the public text before it goes out. Submitting is always my decision, one app at a time.

## The first version was bad

It worked, but the benchmark was really bad on all three things I cared about.

- **Design:** I rejected the first three trials. My feedback on one was "most of the design looks boring, typical and using most of iOS core design which are basic."
- **Time:** The second trial took 48 hours, and part of that was waiting on me.
- **Tokens:** Runs peaked at 2 to 3 billion tokens each, counting cached context that gets read again.

So I went through the logs and worked on each one.

## Fixing design

At first, every time I rejected a design I turned the reason into a rule. After a few trials I had a long list of rules and the apps were still boring. One of them passed every check and looked like stock iOS.

What worked was showing it apps I like. I went through boards of real apps and picked my favorites, and that library is now 19 apps. Each run picks two or three of them to compare its own design against.

<div class="post-compare">
  <figure>
    <img src="/assets/img/harness/before-turnbook.jpg" alt="An early trial app with white cards and a standard blue button" loading="lazy">
    <figcaption>An early trial, designed from my list of rules</figcaption>
  </figure>
  <figure>
    <img src="/assets/img/harness/after-divebell.jpg" alt="Divebell, with a small submarine lighting a dark reef above a focus timer" loading="lazy">
    <figcaption>Divebell, designed from a real app I loved</figcaption>
  </figure>
</div>

By the time of the talk I had reviewed two more demos myself, and both passed in the first round. I still complain about the logos though.

## Fixing tokens

I looked at where the tokens were going, and 97% of them were the model re-reading context it already had. In one run, the orchestrator (the agent that starts and checks on all the other agents) re-read about 640 million tokens by itself. Nearly half of its calls were just checking on other agents.

Three things helped the most.

**Scripts.** A lot of what the agents did by hand was the same every time, like running each check one by one or looking up an old decision. Those are scripts now. My rule of thumb is that if an agent does the same thing twice, it becomes a script.

**Smaller context.** Each stretch of the run gets a fresh session, and agents read screenshots at half size. That took a screenshot from 4,105 tokens to 1,135, and a run reads thousands of them.

**The right model and effort for each type of work.** In my first trial, all 115 agents ran on the same model. Now I pick the model and the effort, which is how much reasoning it does, by the type of work:

| Type of work | Model | Effort |
|---|---|---|
| The build plan | Fable | xhigh |
| Orchestrator, design system, screen flow | Opus | high |
| Naming, code review, App Review audits | Opus | high or xhigh |
| Code, screens, art, copy, screenshots | Sonnet | high or medium |
| Grading | Sonnet | high |

I ran small experiments to get here, only one or two runs per setting, so I wouldn't treat them as a real benchmark. Code reviewers at xhigh found about 30% more real issues than at high, for 22% more cost. Max effort cost 3.3 times as much as high and found nothing more.

## Fixing time

The first fix was running things in parallel. Naming, research and the design directions all start together. Up to three parts of the app get built at once, each in its own git worktree. When the demo lands on my phone, the testing and App Store setup start right away instead of waiting for me.

The second fix was spending less time in simulators, which is where most of the clock was going. Out of 38 hours of simulator time, 59% went to screenshots, and a lot of those were screens that hadn't changed. One run lost 16 hours to a single test that hung. Now the harness only retakes the screens that changed, and a watchdog stops anything that stalls for 15 minutes.

Here's how the early runs compare to the latest one I had for the talk:

| | Early runs | Latest run |
|---|---|---|
| Design | First three rejected | Approved |
| Time | 48 hours | About 16 hours |
| Tokens | 2 to 3 billion | 1.26 billion |
| My hands-on work | About 2¾ hours | About 40 minutes |

It isn't a perfect comparison. The latest run never had to wait on me, and the hands-on times are the harness's own estimates.

## It learns from every run

I learned this one from Stephen: log every time the harness gets used, with details, so you can look back and see what could be improved.

Each run writes down what broke, what was slow, what it cost and what I said about it, word for word. Those turn into lessons, and the next run reads the open ones before it starts. When I gave the talk there were 363 lessons from 11 runs, and 211 of them were already fixed in the harness.

## Some of the checks lied

I didn't expect this one. Some checks were passing while testing less than they claimed. One reported 64 of 64 screenshots captured, but every light mode screenshot was actually dark. Another said the legal pages were live when the site was still serving the old text.

Now every check has to print what it covered, and I want to see every new rule fail at least once, on something that's actually broken, before I trust it.

## If you want to build one

- Put the harness where the work isn't code.
- Log every run in detail, and use the log to decide what to fix next.
- Choose the model and effort by the type of work.
- If an agent does something twice, make it a script.
- Show it real examples of what you like. Rules didn't work for me.
- Make every check fail once before you trust it.

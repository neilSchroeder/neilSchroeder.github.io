---
layout: single
title:  "The Value of Scientific Training"
date:   2026-12-30
excerpt: "Verifying solutions trumps hand-writing algorithms"
categories: software-engineering
tags:
  - education
  - llms
  - software-engineering
---

## Automating the 2x4

I heard a great analogy earlier this year (2026) in [an interview conducted by Hank Green with Sherri Davidoff](https://www.youtube.com/watch?v=V6pgZKVcKpw) where she likened the new age of LLM tools (Mythos, Astra, Fable, etc.) to early changes in the construction industry. The coding industry hasn't been around all that long. Realistically, it's only been 75 years or so. For a long time we were using our knowledge to build by hand, in the same way that &mdash; for many hundreds if not thousands of years &mdash; we used basic tools to build houses. And then at some point we needed to build significantly more houses, and technology advanced far enough that it was prudent to automate the production of the building materials. Like the 2x4. And it was disruptive when this happened; people lost their jobs, people changed industries, skilled laborers had to learn new professions or adapt. But some people still bothered to learn how to hew timber into beams and posts and build a home from scratch. 

The coding industry seems to have started the process of automating the proverbial 2x4. I wish I could get back the time I spent relentlessly memorizing problems on leetcode, if I could I'd have spent it learning how to build stacks, how good systems are built, and how they grow. Is it useful these days to know how to reverse a linked list? Maybe (imagine the author shrugging). Is it useful to know how to write a quicksort with pivots? Should you know how to write A* from scratch? Again: maybe. But for most people I suspect it's more worth the time to study both good and bad system design. It's valuable to know common pitfalls of system design, but it's also good to know how elegant systems work and scale. Many of the code grinding algorithms aren't a great way to become a good programmer anymore, the machine can write it, or honestly someone else has written it and it's open-sourced. 

This is not to say that one should completely abandon all knowledge of 2x4s. It's really good to know where a 2x4 is sufficient, and where it isn't. If you use a single 2x4 across a load-bearing span, your house might collapse. You should know _how_ the house is constructed, but in today's day and age people can focus more on principles of design. Does this room go here? Does it make sense to put drawers perpendicular to the oven? How much traffic does this hallway get? 

Alright, that's enough of the house metaphor.

## Scientific Training

I was taught that the first thing you should do with a problem is to draw a picture, assuming you already have the problem statement. If you don't have a well formed problem statement you'll have to try to build one, but that's a whole game of requirements and visioning and products and I do not envy you. 

But the picture you draw is going to provide you with a lot of value. Draw out all the pieces, write out the requirements you know, try to picture your constraints. Once the picture is there you can identify strategies that will solve it. Since I'm a physicist by training I'll pick on some physics examples. 

Here we go: consider a block sliding down a ramp, assume friction between the block and the ramp. What's the acceleration of the block? You always start with a picture. When I graded physics exams I gave points for just drawing one. Once you have your picture you have two possible approaches. You can start with energies, or you can work with forces. In this case, I have the foresight to know that working with forces is the better strategy. Forces give you the acceleration directly. Energies relate force and distance to speed, which is useful, but gets you to acceleration by a longer road.

Okay, you solved for the acceleration and you find `a = g(sin θ − μ cos θ)`. So how do you know it's right? Start with the units, do some dimensional analysis. The only thing with units in that equation is `g` and it has units of acceleration, so we pass the first test. What happens if the ramp is infinitely steep (`θ = 90°`)? `cos(θ)` goes to zero and you get `g`, as expected since the block is in freefall. What happens if the ramp isn't a ramp (`θ = 0`)? The equation predicts an acceleration of `−μg`. If the block was already moving, that's actually right: friction slows it down. But if the block starts at rest it should stay at rest, and instead the equation says it accelerates backwards, which is nonsense. The same thing happens on any ramp shallow enough that `tan θ < μ`, where the equation says a resting block should accelerate _uphill_. What happened? How did we start? We started by assuming the block is already sliding downhill, so we set up the problem assuming that the forces weren't balanced and that friction was resisting the slide. If friction is strong enough to hold the block in place, there's no slide to resist. This was the right approach, but the solution breaks if you break its assumptions, so write it all down.

This type of thinking works wonders in software. Ask the questions that _verify_ your solution. What happens with zero rows? A billion rows? Two writers? Replacing `user` with `admin` in the url? Be both practical, and assume something impractical will happen anyway.

Being practical when building usually comes in the form of some back of the napkin math. What request rate do you actually need to support? [Shopify's edge peaked at 13.1 million requests per second over Black Friday weekend 2026](https://shopify.engineering/bfcm-war-room). An internal tool might see 100 a day. Those are different engineering problems, so find out which one you have before you design for it. Will it be accessible overnight? Are you operating in multiple time-zones? Do you expect all traffic to be evenly distributed? Thinking like this works in your favor, even when you're borderline obtuse. While interviewing for a position as a machine learning engineer, I was asked "In Python, write a function to find the index of a given value in the following sorted array of integers: `arr = [2, 3, 4, 7, 10, 11, 20, 37]`". My first answer looked like this:

```python
def find_index(val: int, arr: list[int]) -> int:
    """ return the index of val in a given array """
    return arr.index(val)
```

"Arrays in Python have a built in function for this with extremely well defined and tested behavior." My rationale? Someone else invented this wheel, I'm not going to waste company time re-inventing something so trivial. The interviewer then asked "Sure, can you do it from scratch?". "Sure, the array is 8 elements long, and no information about _other_ arrays was provided you can just brute force it." I got a chuckle for that one. "Can you solve it faster than that?" "Okay, I've never written binary search from scratch, but I can work it out". That was true &mdash; I had never written it from scratch, but I knew how it worked &mdash; and I did. It took me 20 minutes to make sure it was right, but I showed my work. I later found out that my ability to problem solve and my practical, constraint-driven, approach to the solution was a big part of what got me the job. 

Outside the classroom, there is no answer key. So, when I was teaching I deliberately never came to class with the correct answer (numerically). But I'd always work the problems out from picture to the form of the solution, and if people asked me "is this right?" I would answer honestly and say "I don't know. How did you get there?". There's rarely exactly one solution, one number, for real world problems. But there are logical ways to construct a possible solution, and you should be prepared to defend your solution logically. 

And that's especially true today. Folks are allowing AI in interviews now, and asking about _why_ you built what you did. Why that database? Why this class structure? And just prompting without thinking will make you look foolish in that interview. 

But this is just a way of thinking that you lay over domain knowledge. The approach is informed. Without years of practice writing code, and reading quite a few books, and watching quite a few videos I could maybe have been a good guide for scoping a product, but I'd never have been able to build it. 

So what is the value of scientific training? It isn't knowing the answer. It's the habit of asking how you'd find out if the answer were wrong. The machine can cut the lumber, and increasingly it can frame the walls too. You still need to know whether the house will stand. So learn your domain, draw the picture, and then try to break it.
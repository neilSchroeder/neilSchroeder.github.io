---
layout: single
title:  "AI in the Classroom"
classes: classroom-essay
date:   2026-12-25
excerpt: "Reflections on how AI may change learning, research, and the skills students develop."
categories: software-engineering
tags:
  - education
  - machine-learning
  - llms
---

<p class="classroom-essay__subtitle">Christmas musings, observations, and reflections on options for AI as an educational tool</p>

## My background

I started my undergraduate degree in physics with a minor in math in 2014, graduated in
2017, and went directly to graduate school for a PhD in high energy physics. During that
time I realized academia wasn't for me and pivoted to a thesis focused on software 
development. I spent a lot of time reading forums, reading books, reading personal 
philosophies and blogs of famous software developers, and more importantly I spent a lot
of time thinking about how code was connected. 

I graduated with my PhD in 2024, when AI and LLM assisted code development was well
under way, but as of writing the frontier models are Astra-6.3 and Opus/Mythos-5.6. The
times today look way different than they did back in late 2022 when I entered the 
private sector as a machine learning engineer. At the time, the only way people were 
writing AI-assisted code (from the view of my small sphere) was through Github Copilot 
or just prompting via a chat interface and copying and pasting back and forth. 

## Some reflections

### On graduate school and the impact of AI on academia

I regularly go back to the code that I wrote for my thesis and review it for all kinds of things: efficiency, structure, usability, correctness, test coverage. All the usual suspects for improving or revisiting my ability to think about the problem I was trying to solve. 

The most recent time I visited it was much different. LLM tools have come far enough that I was able to test whether the process I had come up with was actually the "best" option available for the class of problem. This seems like a good example of how much different the state of AI-assisted development is these days. I just had to think about what kinds of approaches were interested, or conceptually "better" than what I had actually implemented, ask for a few best options as recommendations, and then say "now go test them and report back" and I got to walk away and go read a book. 

And that really got me thinking about a recent interaction I had with one of my mentees at work, who asked me "Do you think AI will dilute the quality or meaning of a PhD?". I'm still thinking about it months later, and I'm not convinced I have a good answer yet. 

I think if I'd had access to AI during my PhD it would have helped with a few pretty important things with my research. First, I knew the importance of documentation and I harped on it to my advisor, my post-docs, and everyone around me. And I got so little traction. I never had the time I needed to document how it worked and why it worked that way, how to run things, how to modify things. AI changes that. I no longer have to spend hours documenting. I can work from docstrings up to actual how-to articles in minutes. Second, but probably most importantly, is testing &mdash; checking correctness, checking corner cases, validation, and all that jazz. No one had ever taught me how to write software; code, sure. But, software is a whole other thing. In recent visits to my old code I've found bugs that probably had non-negligible impacts on the quality of the results. Granted they're guaranteed to be covered by the uncertainties we included, but it bothers me that it could have been better. And I didn't know how to catch them all, or didn't take the time to do it because it would have taken me weeks to come up with the right checks, cross checks, and plots; and even then I wouldn't have written a single unit test. It just wasn't something I was aware of, let alone know how to do. And third, exploring other options, better methods, and making my code better also wasn't something I had time for. I had enough time to find a good enough solution, implement it, test it, convince everyone else it was good enough and then move on. 

But I also think it would have been pretty detrimental in other ways. I have never been a great writer, I get stuck in the weeds and I find it to be tedious. I had a hard enough time not directly copying other peoples' work for some sections of my thesis that I can only imagine with an LLM tool that was okay at writing I would have off-loaded all of that work to the machine, and written an exceptionally bad thesis instead of a tolerable one. 

Generally I think this is how it will affect a lot of the sciences at the graduate/academia level. Better testing, wider nets, some better technical documentation, worse writing. I don't think it will make more PhDs, nor do I think it will really dilute the quality of a PhD &mdash; though it may change how or what people think critically about problems, away from technical implementations and detailed specifics and more toward system design and how the pieces interact. I think it may actually result in _fewer_ PhDs, at least for a little while. People are seeing that AI tools can solve many of the open problems we have: Riemann, Navier-Stokes, Yang-Mills, etc. And I think that this will discourage many young folks from pursuing a PhD. Until we have a societal adaptation period I suspect graduate enrollment will drop OR graduate departments will slowly be defunded until they can no longer stay open. Both will result in lower graduate admissions, and the number of PhDs being conveyed in 5-10 years will see a _sharp_ decline. 

### on undergrad and the impact of AI on education

Strangely enough, I have a hard time considering my PhD experience as formal "education". It was honestly more of an apprenticeship with a lot of tests, and then a period of residency as a researcher. This is a fascinating observation that has just occured to me. 

But undergraduate degrees are almost entirely education, with very few practical skills baked in. And from what I can tell there are two things currently affecting the quality of the education in the US. First is covid. The covid kids are having a _really_ rough time adjusting and catching up to what they lost during the ~2 years of at-home education they had to endure. This has had a hugely detrimental impact that is compounded by AI seeming "solving" this problem for many of them. And I think it's an age bounded, and/or maybe regionally bounded, issue. Look young enough &mdash; say, early middle school &mdash; and the kids hate AI, and shame others for using it. Look a bit older and it seems that it's not so much the case. And the worst part of all of this is the reinforcement bias of only seeing the worst of the worst examples on social media. Lots of teachers are complaining, more than ever before, and seeming more than is statistically reasonable for increased access or prevalance of teachers on social media. Which makes me think things are actually getting worse. And given the state of funding for education in the US, I'm triply inclined to believe it. 

Many teachers are complaining of students getting to college without basic mathematics skills (like addition or multiplication) &mdash; I find this boggling. Some lack the ability to construct a paragraph &mdash; I find this much more plausible, if only because that's not how anyone communicates in casual conversation, especially via text. I find these complaints concerning, but they seem to have relatively little to do with the impact of AI on education. Maybe one could argue that the advent of AI tools has made it even harder for these students to learn these skills as the machine has taken it away from them. But then that would have been true of the calculator, and if my memory serves people said many of the same things about calculators as they have about AI tools. And lo and behold, the calculator did not take away people's ability to do basic mental math. It just changed the scope of quickly accessible math, and sped up basic arithmetic. This is not to say that I feel the same way about AI tools. They deserve intense skepticism if only because they are free and an economically oriented thing. The companies developing them do not have humanity's best interests are heart, nor do they build them in reasonable ways for people to use for learning. They are intended as &mdash; or if not intended they they certainly function as &mdash; a means to extract more value from fewer people and aggregate knowledge and therefore power in the hands of a small number of extremely wealthy people. 

However there are many other cases of professors and academia not adapting to the rise in use and prevalence of AI tools. I heard an example from a friend recently of students being tasked on a no-internet final to build a SQL database from scratch and wire up an API for interactions in Java. Some 80% of the students failed, and the professor blamed it on students use of AI throughout the semester. It's stories like this that really rub me the wrong way. This feels like a bad faith construction of a test for many reasons. First and foremost the students were not asked to _practice_ these kinds of problems in a no-internet environment. Testing should be an exercise in taking multiple elements of _practiced_ problem solving and stringing them together to demonstrate understanding of the core principles and how to apply them. With most major universities having deals with AI in some shape or fashion or AI companies having deals for students, it makes sense to alter the test design around how people are solving these problems. Students don't need to know the exact details of how to build a SQL database from scratch, but they should know what a SQL database _is and how and when to use one_. Students don't need to know how to perfectly implement an API in a specific language, but they should know how APIs work and when to use one. This test would have been significantly better design to ask the students a much more practical set of questions and construct the question like:
> "You are approached by a project manager and given the following requirements ... Design a system using elements from this course to meet the provided requirements. Be sure to specify any tests you think are necessary, or extra considerations beyond the requirements that may be blocking your ability to design a functioning product." 

In todays coding it is less important that you know the specific implementation and syntax for each element of the system, and significantly more important that you know the elements available to you, how they work, and how to put them together in a way that makes logical sense given a set of constraints. 

## Some ways the industry could change to offer actual educational tools

The case above is a start to how academia at the level of course design can start to modify how they administer tests or test for understanding. And I suspect that much of testing will shift back to blue books with written answers. What better way to guarantee that students aren't cheating, and written notes/tests are (anecdotally, and I am sure I've heard this many places though I do not know the truth of it) better for retention of information. 

However, one thing I haven't seen yet is AI with guiderails for education. AI is a vast wealth of human knowledge, and for many educational purposes is fantastic for providing information in a form that students can understand or ask for it to be presented differently for better understanding. Why not build an interface with a classification layer that prevents providing solutions to input problems. Instead of students being able to say "solve this for me" with a picture or copying and pasting; _force_ the students to interact in a productive way: "Show me an examples of how to solve this kind of problem, I'm having a hard time starting it" and then get back some great tools for actually learning. It seems to me that this would work especially well in the prescriptive sciences such as physics, maths, chemistry, engineering, etc. while for writing I struggle to know how to approach mitigating this problem. As I've already mentioned writing is not my forte. So I will leave those musings to others. 

## Conclusions

AI can be a great tool for education, but not in its current form. It's certainly having an impact on education now, especially at the undergraduate level, and it's here to stay whether or not anyone likes it. With how AI is currently going I think the first impact on graduate school will be writing quality, and the second will be a sharp decline in graduate school enrollment (especially in the US, or maybe especially by Americans). LLMs are changing rapidly, and it is certainly and uncertain time. A healthy amount of skepticism will go a long way toward keeping folks safe and probably happier. 
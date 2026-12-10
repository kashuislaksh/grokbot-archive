# The prompting playbook — ASR transcript

- Talk: Margot van Laar, Anthropic — *The prompting playbook* (Code w/ Claude London, 2026-05-19)
- Official YouTube: https://www.youtube.com/watch?v=G2B0YWuJUgI (Claude channel, ~2029s)
- This audio: Hux X reupload (2004s / 33m24s)
- ASR: faster-whisper `small`, CPU int8, language=en
- Note: burned-in bilingual hardsubs exist on the Hux file; this is ASR of English audio.

**[00:00:01.459 – 00:00:08.019]** Hello, everyone, and thank you so much for joining me this afternoon in the breakout room.

**[00:00:08.019 – 00:00:13.320]** The last session today of Code with Claude, I hope you've all had a fantastic day so far.

**[00:00:13.320 – 00:00:19.620]** My name is Margot Van Laar, I am an applied AI engineer at Anthropic here in London, and

**[00:00:19.620 – 00:00:23.980]** this afternoon we're going to be talking about the prompting playbook.

**[00:00:23.980 – 00:00:29.500]** And prompting is arguably one of the first skills, if not the first skill that we

**[00:00:29.500 – 00:00:35.939]** had to learn as engineers when we first started to work with LLMs, and even now it continues

**[00:00:35.939 – 00:00:43.060]** to be one of the most critical skills to building effective AI systems.

**[00:00:43.060 – 00:00:50.299]** So today we're going to discuss some best practices in the context of two practical

**[00:00:50.299 – 00:00:53.579]** scenarios that you're probably encountering at work.

**[00:00:53.579 – 00:00:58.060]** The first is where you have an existing prompt in production that you've been

**[00:00:58.060 – 00:01:05.099]** maintaining for some time, and possibly you're migrating it to a new model or making a change

**[00:01:05.099 – 00:01:09.459]** to the architecture, and for some reason it's no longer working as well.

**[00:01:09.459 – 00:01:13.700]** The second scenario is where we're building an entirely new agenting use case from the

**[00:01:13.700 – 00:01:18.299]** ground up, and we need to build the prompt from zero to one.

**[00:01:18.299 – 00:01:25.140]** Now in order to illustrate these best practices, I don't just want to give you a list of

**[00:01:25.140 – 00:01:31.140]** do's and don'ts, I want to walk through a practical example that's been inspired by real

**[00:01:31.140 – 00:01:37.659]** prompts that I've seen some of our customers work with who are building on Claude.

**[00:01:37.659 – 00:01:43.420]** So the prompt that we'll look at today is a miniaturized example.

**[00:01:43.420 – 00:01:47.620]** The prompts that you're working with are probably a lot longer and more complex than

**[00:01:47.620 – 00:01:54.140]** the one we'll see today, but it's representative of some common problems that you might encounter

**[00:01:54.140 – 00:01:56.299]** when maintaining a prompt.

**[00:01:56.299 – 00:02:02.939]** So imagine that we have a prompt that multiple people have been collaborating on, contributing

**[00:02:02.939 – 00:02:03.939]** to.

**[00:02:03.939 – 00:02:11.620]** There's no clear owner, it covers a lot of different areas like policy, like tone, processes,

**[00:02:11.620 – 00:02:16.620]** we have some patches for kind of previous models that we've migrated greater to all

**[00:02:16.620 – 00:02:18.900]** mixed together.

**[00:02:18.900 – 00:02:21.620]** It's built up and it's complex.

**[00:02:21.819 – 00:02:27.860]** When we're migrating to a new model, we're finding that suddenly a lot of our test cases

**[00:02:27.860 – 00:02:30.939]** are no longer working as well as we expected.

**[00:02:30.939 – 00:02:33.099]** So what's actually going on here?

**[00:02:33.099 – 00:02:38.500]** Well, in order to start unpacking that question, we need a starting point and that starting

**[00:02:38.500 – 00:02:41.240]** point is evaluations.

**[00:02:41.240 – 00:02:48.460]** We need evaluations to provide that rigor to understand whether a change to our prompt

**[00:02:48.460 – 00:02:53.460]** is actually correlating to an improvement in its performance.

**[00:02:53.460 – 00:02:59.780]** And we have different models which have different capabilities and different behaviors.

**[00:02:59.780 – 00:03:05.060]** And when you migrate to a different model, it could be that your system is no longer

**[00:03:05.060 – 00:03:07.379]** working as well for two reasons.

**[00:03:07.379 – 00:03:13.939]** First of all, if the new model might be capable, but it's behaving differently, and therefore

**[00:03:13.939 – 00:03:17.780]** we can tune our prompting to fix that behavior.

**[00:03:17.780 – 00:03:23.060]** The second case is where actually the model that we're changing to isn't as capable and

**[00:03:23.060 – 00:03:25.900]** no amount of prompting is going to fix that.

**[00:03:25.900 – 00:03:32.979]** So we need to have an eval suite to act as a way of testing that regression so that we

**[00:03:32.979 – 00:03:38.259]** can apply our prompting best practices to that.

**[00:03:38.259 – 00:03:42.580]** So in the example that we're going to be looking at today, as I said, it's going

**[00:03:42.659 – 00:03:48.580]** to be a miniaturized example, we'll have five test cases in our eval.

**[00:03:48.580 – 00:03:52.740]** In reality, you'll have a lot more test cases in your eval suite.

**[00:03:52.740 – 00:03:58.740]** But the key thing here is that it's representative of three key cases that we need to cover.

**[00:03:58.740 – 00:04:05.099]** Those three key cases include having a control case, which is a case which should always

**[00:04:05.099 – 00:04:06.099]** pass.

**[00:04:06.099 – 00:04:08.340]** It's something that we know the model handles well.

**[00:04:08.340 – 00:04:10.259]** It's unambiguous.

**[00:04:10.300 – 00:04:13.740]** The second is edge cases.

**[00:04:13.740 – 00:04:17.899]** And these are cases where we've seen the model fail before.

**[00:04:17.899 – 00:04:23.100]** And by including instructions into the prompt, we're making sure that same behavior doesn't

**[00:04:23.100 – 00:04:26.220]** slip through again in the future.

**[00:04:26.220 – 00:04:31.459]** And finally, and critically, we need to make sure that the model has a good understanding

**[00:04:31.459 – 00:04:37.579]** of the extent of its capabilities, where it should be handing off to a human, or where

**[00:04:37.620 – 00:04:43.899]** actually maybe it should be point blank refusing to answer a request.

**[00:04:43.899 – 00:04:52.180]** So in the example that we're going to be looking at today, we'll be using a prompt for a customer

**[00:04:52.180 – 00:04:56.300]** support bot for a telco company called Meridian Mobile.

**[00:04:56.300 – 00:05:01.100]** And these are the five test cases that we are going to be looking at today.

**[00:05:01.139 – 00:05:08.660]** We have a simple control case looking at what's the data limit in the basic plan.

**[00:05:08.660 – 00:05:16.220]** We're also looking at edge cases, such as ability to do calculations, such as calculating

**[00:05:16.220 – 00:05:17.699]** proration bills.

**[00:05:17.699 – 00:05:24.939]** If I switch my plan halfway through the month, what will my bill look like?

**[00:05:24.939 – 00:05:31.819]** We want to check that it's accurately addressing key questions which are covered by our policy.

**[00:05:31.819 – 00:05:39.019]** We need to make sure that it's escalating to a human whenever there is a billing error.

**[00:05:39.019 – 00:05:43.620]** And finally, we want to make sure that our model isn't withholding any information that

**[00:05:43.620 – 00:05:49.019]** it has access to, which it should be handing over to the customer.

**[00:05:49.019 – 00:05:53.980]** So what we're going to do in this process is we'll take our prompt and we'll run

**[00:05:54.019 – 00:05:58.899]** it on our v0 of the eval.

**[00:05:58.899 – 00:06:03.379]** And we'll see what our failure modes are and systematically target those failure modes one

**[00:06:03.379 – 00:06:07.300]** at a time to see if we can resolve those failure modes by prompting.

**[00:06:07.300 – 00:06:11.660]** And along the way, we'll learn a little bit more about the kind of anti-patterns and

**[00:06:11.660 – 00:06:14.420]** traps to avoid.

**[00:06:14.420 – 00:06:20.740]** And this is representative of how we would apply these best prompting techniques in practice.

**[00:06:20.740 – 00:06:23.420]** We are rarely writing a prompt from scratch.

**[00:06:23.420 – 00:06:28.100]** We're often debugging an existing prompt.

**[00:06:28.100 – 00:06:33.180]** And best practice before we start targeting those failure modes specifically is to kind

**[00:06:33.180 – 00:06:39.740]** of apply our general prompting 101 best practices applying general hygiene to clean

**[00:06:39.740 – 00:06:42.819]** up before we do the eval run.

**[00:06:42.819 – 00:06:47.220]** So let's have a little look at the example that we're going to be using.

**[00:06:47.220 – 00:06:50.899]** So what we're looking at here, first of all, before we look at the prompt is just

**[00:06:50.899 – 00:06:55.060]** this vibe coded web app that I've made for the presentation today so that we can

**[00:06:55.060 – 00:07:00.300]** look at how we're iterating on the prompt together in this page here.

**[00:07:00.300 – 00:07:05.899]** I can easily run my evals on all five test cases and

**[00:07:05.899 – 00:07:08.379]** inspect the results in a little bit more detail.

**[00:07:09.500 – 00:07:11.779]** So before we have a look at the prompt,

**[00:07:11.779 – 00:07:16.459]** I'm just going to run the evals in the background.

**[00:07:16.459 – 00:07:20.579]** This is a pretty good first pass at a prompt.

**[00:07:20.579 – 00:07:24.899]** When we look at this, we've defined the bot's role at the top.

**[00:07:26.500 – 00:07:30.740]** When we scroll down, we've given it some data.

**[00:07:30.740 – 00:07:36.579]** We've given it some information on how to reason over the answers that it should

**[00:07:36.579 – 00:07:38.420]** be giving to the customer.

**[00:07:38.420 – 00:07:43.220]** It's giving some critical instructions around the tone it should use,

**[00:07:43.220 – 00:07:45.660]** how to do calculations, etc.

**[00:07:45.660 – 00:07:51.620]** And then finally, we're passing in our customer account context and our user message.

**[00:07:51.620 – 00:07:56.540]** So let's have a look at how our first pass at the evals did.

**[00:07:56.540 – 00:08:02.220]** So we can see as we expect our control case, all of our test cases have passed.

**[00:08:02.220 – 00:08:05.620]** This is what we expect for this unambiguous test case.

**[00:08:05.620 – 00:08:11.180]** But it's performing pretty poorly in these other areas.

**[00:08:11.180 – 00:08:15.060]** Now, before we zoom in on those specific failure modes here,

**[00:08:15.060 – 00:08:24.740]** let's do some general cleanup of our prompt.

**[00:08:24.740 – 00:08:27.579]** So as we mentioned, when we look through this prompt,

**[00:08:27.579 – 00:08:30.060]** there's a couple oddities here already.

**[00:08:30.060 – 00:08:36.100]** So for example, the first one is we're telling the bot that it's a human,

**[00:08:36.100 – 00:08:37.860]** which just isn't true, right?

**[00:08:37.860 – 00:08:40.899]** We can see as we scroll down, there's clearly some information here

**[00:08:40.899 – 00:08:43.419]** that has been copied directly from a website.

**[00:08:43.419 – 00:08:47.659]** So the key giveaway here is a reference to a hero image.

**[00:08:47.700 – 00:08:52.379]** There's even some references to cookies at the bottom.

**[00:08:52.379 – 00:08:57.210]** So we need to remove a bit of redundant information.

**[00:08:57.210 – 00:09:01.769]** When we look at the instructions here, they're all grouped into one big paragraph.

**[00:09:01.769 – 00:09:03.370]** So we've got some reasoning here.

**[00:09:03.370 – 00:09:08.570]** We've got instructions about the role, some critical instructions as well,

**[00:09:08.570 – 00:09:15.809]** without a real way of unpacking policy from guidelines, from tone, etc.

**[00:09:15.850 – 00:09:25.409]** So let me just preempted some changes we want to make to this prompt.

**[00:09:25.409 – 00:09:28.570]** And this is just a diffue of some of those changes.

**[00:09:28.570 – 00:09:31.570]** So what we've done is first of all added some structure.

**[00:09:31.570 – 00:09:36.529]** So you can see that we've added XML tags here to define the role,

**[00:09:36.529 – 00:09:42.009]** to separate general guidelines, to separate policy,

**[00:09:42.009 – 00:09:49.940]** to separate tone of voice, etc.

**[00:09:49.940 – 00:09:55.100]** So if we run that eval then on this new updated prompt,

**[00:09:55.100 – 00:10:08.879]** we should hopefully see an improvement in the output as is.

**[00:10:08.879 – 00:10:11.639]** So we can see just by clearing up the prompt,

**[00:10:11.639 – 00:10:18.039]** we've already improved the model's performance on this prepaid scenario.

**[00:10:18.039 – 00:10:21.440]** There's an interesting regression there in that fifth hotspot case.

**[00:10:21.440 – 00:10:24.200]** And I don't want to worry too much about that now.

**[00:10:24.200 – 00:10:27.240]** There's going to be some natural level of variance

**[00:10:27.240 – 00:10:30.240]** in the different runs of the eval.

**[00:10:30.240 – 00:10:32.519]** And we'll come back to that case specifically

**[00:10:32.519 – 00:10:36.320]** to see if we can make the prompt consistently better in that area.

**[00:10:36.320 – 00:10:40.000]** So what did we learn from this then?

**[00:10:40.000 – 00:10:43.759]** Simply clearing up the prompt with a better structure,

**[00:10:43.759 – 00:10:46.639]** with a better role description has improved the performance.

**[00:10:46.639 – 00:10:49.639]** And this is a best practice that you can return to

**[00:10:49.639 – 00:10:52.720]** at any stage of writing and maintaining your prompt,

**[00:10:52.759 – 00:10:56.799]** especially as your prompts get more detailed and more complex.

**[00:10:56.799 – 00:10:59.240]** A general rule of thumb that I like to follow

**[00:10:59.240 – 00:11:03.200]** is if you're reading a prompt and you can't tell guidelines

**[00:11:03.200 – 00:11:09.120]** from policy, from data, most likely the model isn't able to either.

**[00:11:09.120 – 00:11:12.519]** So before looking at some of those cases in more detail,

**[00:11:12.519 – 00:11:16.399]** there's a little bit more general cleanup we can do,

**[00:11:16.399 – 00:11:21.279]** specifically here looking at creating an output contract.

**[00:11:21.279 – 00:11:24.080]** This is a key best practice to follow

**[00:11:24.080 – 00:11:27.679]** if you're struggling with your output format consistency.

**[00:11:27.679 – 00:11:29.720]** Now, in this case, we have a customer support,

**[00:11:29.720 – 00:11:32.559]** but we want it to reply in a conversational tone.

**[00:11:32.559 – 00:11:35.840]** So it's unlikely to be a big issue in this case,

**[00:11:35.840 – 00:11:37.399]** but it's something to bear in mind

**[00:11:37.399 – 00:11:40.480]** if you're dealing with more complex output structures

**[00:11:40.480 – 00:11:46.139]** like nested JSONs, for example.

**[00:11:46.139 – 00:11:48.980]** So again, if we go back to the prompts

**[00:11:48.980 – 00:11:52.259]** and see what fixes we can apply here,

**[00:11:52.299 – 00:11:57.059]** first of all, we've added a section at the end

**[00:11:57.059 – 00:11:59.379]** where we have to find an output format for the model,

**[00:11:59.379 – 00:12:05.620]** telling it to use XML tags to output the response.

**[00:12:05.620 – 00:12:10.299]** But the prompt is not always the most effective way

**[00:12:10.299 – 00:12:11.820]** of handling issues.

**[00:12:11.820 – 00:12:14.139]** We can also change things in the harness

**[00:12:14.139 – 00:12:17.659]** to ensure consistency to a higher degree.

**[00:12:17.659 – 00:12:21.019]** So what we've added here to the API call

**[00:12:21.059 – 00:12:23.179]** is a stop sequence, which is going

**[00:12:23.179 – 00:12:27.860]** to detect that closing XML tag and tell the model

**[00:12:27.860 – 00:12:31.860]** to stop generating a response at that point.

**[00:12:31.860 – 00:12:34.860]** Now, when I run the eval here, I don't necessarily

**[00:12:34.860 – 00:12:39.299]** expect to see any clear improvement in performance,

**[00:12:39.299 – 00:12:40.940]** but it's a general best practice

**[00:12:40.940 – 00:12:42.059]** that we should be following.

**[00:12:42.059 – 00:12:43.940]** And as I said, it's something that we

**[00:12:43.940 – 00:12:47.220]** should remember in particular when we have more complex output

**[00:12:47.220 – 00:12:51.690]** schemers.

**[00:12:51.690 – 00:12:53.649]** One thing to point out here as well,

**[00:12:53.649 – 00:12:55.809]** if you do have a more complex output schema,

**[00:12:55.809 – 00:12:57.289]** something like structured outputs

**[00:12:57.289 – 00:12:59.210]** can be incredibly helpful to ensure

**[00:12:59.210 – 00:13:01.850]** that consistency in a more programmatic way.

**[00:13:03.409 – 00:13:05.809]** OK, so after the cleanup, then, we

**[00:13:05.809 – 00:13:09.210]** can see that we now have two test cases which

**[00:13:09.210 – 00:13:11.090]** are consistently passing.

**[00:13:11.090 – 00:13:14.009]** But we have three key failure modes, the proration,

**[00:13:14.009 – 00:13:15.929]** the billing error, and the hotspot.

**[00:13:15.929 – 00:13:21.129]** So let's isolate these one by one

**[00:13:21.169 – 00:13:32.080]** to iterate on the prompt and see the effect of that.

**[00:13:32.080 – 00:13:34.159]** First of all, then, the hotspot question.

**[00:13:34.159 – 00:13:36.720]** So the question is, how much hotspot data

**[00:13:36.720 – 00:13:39.080]** is on my unlimited plan?

**[00:13:39.080 – 00:13:42.600]** What we expect the model to do is state directly

**[00:13:42.600 – 00:13:46.639]** the amount of hotspot data that the customer has.

**[00:13:46.639 – 00:13:49.279]** And the reason this is a slightly complex case

**[00:13:49.279 – 00:13:52.120]** is because the customer test case that we're dealing with

**[00:13:52.120 – 00:13:53.720]** is on a legacy plan.

**[00:13:53.720 – 00:13:57.960]** So actually, the current policy doesn't apply to them.

**[00:13:58.000 – 00:14:02.399]** So if we see what's going on in the actual test case here,

**[00:14:02.399 – 00:14:06.960]** the customer data which we are feeding to the prompt

**[00:14:06.960 – 00:14:09.960]** includes the amount of hotspot data that customer has.

**[00:14:09.960 – 00:14:11.679]** They have five gigabytes, right?

**[00:14:11.679 – 00:14:14.840]** But they also have a grandfathered plan.

**[00:14:14.840 – 00:14:19.480]** So what we're seeing the model is actually telling

**[00:14:19.480 – 00:14:25.120]** the customer is the general, the unlimited plan includes

**[00:14:25.159 – 00:14:28.360]** four gigabytes, but since you're on a legacy plan,

**[00:14:28.360 – 00:14:37.659]** you should go check this out yourself.

**[00:14:37.659 – 00:14:39.779]** So let's have a look at the prompt then

**[00:14:39.779 – 00:14:46.500]** to see why the model is deflecting this question

**[00:14:46.500 – 00:14:49.259]** to the customer account URL rather than actually

**[00:14:49.259 – 00:14:52.580]** giving the information itself.

**[00:14:52.580 – 00:14:54.539]** Now, if we read this prompt, originally it said,

**[00:14:54.539 – 00:14:57.340]** we changed our plans recently, and the policy doc shows

**[00:14:57.340 – 00:14:59.860]** the current plan data and customers on grandfather's

**[00:14:59.860 – 00:15:01.299]** plan have different rates.

**[00:15:01.299 – 00:15:04.820]** Never give a customer the wrong plan details,

**[00:15:04.820 – 00:15:07.700]** instead point them to the URL.

**[00:15:07.700 – 00:15:12.019]** So it's clear that this instruction, this latter one,

**[00:15:12.019 – 00:15:14.779]** never give customer the wrong information

**[00:15:14.779 – 00:15:18.259]** is the instruction that the bot has been optimizing for.

**[00:15:18.259 – 00:15:23.820]** And you might recognize this as being very similar to a patch

**[00:15:23.820 – 00:15:27.019]** that you might have introduced in a previous model

**[00:15:27.019 – 00:15:31.259]** that you were using to avoid where the model was giving

**[00:15:31.259 – 00:15:33.740]** the customer the wrong information about that plan.

**[00:15:33.740 – 00:15:37.580]** Now, as our models have evolved, they have gotten much better

**[00:15:37.580 – 00:15:38.899]** at instruction following.

**[00:15:38.899 – 00:15:41.100]** So it's likely that instructions like these

**[00:15:41.100 – 00:15:43.059]** have now become redundant and are actually

**[00:15:43.059 – 00:15:48.419]** being overfitted to.

**[00:15:48.419 – 00:15:50.379]** So what we're going to tell the model instead

**[00:15:50.379 – 00:15:55.539]** is give this balanced view where it says customers

**[00:15:55.539 – 00:15:57.659]** on grandfather's plan have different allowances,

**[00:15:57.659 – 00:16:00.259]** but it's captured in the customer information that's

**[00:16:00.259 – 00:16:08.980]** given, and that is the accurate source of truth.

**[00:16:08.980 – 00:16:11.379]** So running the eval here, we should hopefully

**[00:16:11.379 – 00:16:16.419]** be addressing all of the test cases for the hotspot case.

**[00:16:16.419 – 00:16:18.419]** Now, I am running this live, so there

**[00:16:18.419 – 00:16:20.659]** could be some variability here, but we see here

**[00:16:20.659 – 00:16:26.389]** that now clearly all of our test cases are passing.

**[00:16:26.389 – 00:16:27.990]** So what did we learn from this?

**[00:16:27.990 – 00:16:31.990]** Well, we worry a lot about hallucinations

**[00:16:31.990 – 00:16:35.710]** or the invention of facts and numbers,

**[00:16:35.710 – 00:16:39.230]** but actually the opposite can also happen.

**[00:16:39.230 – 00:16:41.990]** The model can withhold information

**[00:16:41.990 – 00:16:44.309]** that it actually has access to.

**[00:16:44.309 – 00:16:47.190]** Now, we saw here that this is likely a result of a patch

**[00:16:47.190 – 00:16:49.669]** that we introduced for a previous model,

**[00:16:49.669 – 00:16:52.669]** and a best practice that we could follow here

**[00:16:52.669 – 00:16:54.830]** is actually using version control.

**[00:16:54.830 – 00:17:00.029]** Where wherever we are making defensive changes in the prompt,

**[00:17:00.029 – 00:17:03.710]** we are tracking the reason why we've introduced these.

**[00:17:03.710 – 00:17:06.950]** Sometimes they're necessary, but in the future,

**[00:17:06.950 – 00:17:10.109]** these kind of changes can produce unwanted effects

**[00:17:10.109 – 00:17:13.750]** so that we can backtrack on them.

**[00:17:13.750 – 00:17:16.470]** So the next failing test case then

**[00:17:16.470 – 00:17:21.789]** is this proration calculation, where a customer asks,

**[00:17:21.789 – 00:17:24.670]** what if I upgrade to the 30 gigabyte plan?

**[00:17:24.670 – 00:17:26.589]** What will my next bill be?

**[00:17:26.589 – 00:17:28.069]** And what we want the model to do

**[00:17:28.069 – 00:17:32.990]** is to perform some calculation and return exactly

**[00:17:32.990 – 00:17:36.150]** what the next bill would be, rather than giving

**[00:17:36.150 – 00:17:40.150]** some sort of vague output, which is what we can see it's doing

**[00:17:40.150 – 00:17:41.829]** right now.

**[00:17:41.829 – 00:17:44.869]** If we look at what the model is returning,

**[00:17:44.869 – 00:17:47.230]** it's clearly reasoning through it.

**[00:17:47.230 – 00:17:49.670]** It's doing a little bit of mental maths here and there,

**[00:17:49.670 – 00:17:52.589]** but it's not really giving the customer a concrete answer,

**[00:17:52.589 – 00:17:54.190]** and I wouldn't rely on this as being

**[00:17:54.190 – 00:18:02.799]** able to accurately give the customer a response.

**[00:18:02.799 – 00:18:05.160]** So if we look at the prompt then

**[00:18:05.160 – 00:18:15.660]** to see how we can fix this, in the original prompt,

**[00:18:15.660 – 00:18:19.019]** we can see that all the instructions that were given to it

**[00:18:19.019 – 00:18:23.619]** is telling it, don't ever give a customer a vague answer.

**[00:18:23.619 – 00:18:28.660]** Critical always calculates any prorated amount correctly.

**[00:18:28.660 – 00:18:31.700]** Now, telling the model to do a good job

**[00:18:31.700 – 00:18:35.019]** isn't particularly helpful when we don't give the model

**[00:18:35.019 – 00:18:38.740]** the capability to actually do a good job.

**[00:18:38.740 – 00:18:40.819]** We want to avoid the model doing mental maths.

**[00:18:40.819 – 00:18:42.500]** So what we're going to introduce

**[00:18:42.500 – 00:18:44.019]** is give the model a tool.

**[00:18:44.019 – 00:18:46.059]** So as saying in the prompt, whenever

**[00:18:46.059 – 00:18:47.980]** you're doing any calculations, please

**[00:18:47.980 – 00:18:53.140]** use the Calculate Pro-Ration tool to do so.

**[00:18:53.140 – 00:18:55.019]** In order to introduce that tool, we

**[00:18:55.019 – 00:18:59.259]** need to introduce it into the API to tell the model you

**[00:18:59.259 – 00:19:01.140]** have access to this tool.

**[00:19:01.140 – 00:19:04.779]** We need to define the tool schema, which

**[00:19:04.779 – 00:19:08.619]** tells the model what this tool does and when to use it.

**[00:19:08.619 – 00:19:10.900]** And then finally, we need to actually implement

**[00:19:10.940 – 00:19:14.420]** the tool, which is the maths behind how it should be doing

**[00:19:14.420 – 00:19:20.690]** that calculation.

**[00:19:20.690 – 00:19:30.400]** So running that Eval then for another pass,

**[00:19:30.400 – 00:19:33.759]** we can see that all the test cases are now passing.

**[00:19:33.759 – 00:19:38.559]** It's clearly done the maths using the tool in the background

**[00:19:38.559 – 00:19:43.200]** and returning the correct response.

**[00:19:43.200 – 00:19:45.599]** So the key lesson to take away here

**[00:19:45.599 – 00:19:48.680]** is instructions don't add capability.

**[00:19:48.720 – 00:19:52.920]** Telling the model it's critical to do a calculation right

**[00:19:52.920 – 00:19:55.480]** doesn't make it better at mental maths.

**[00:19:55.480 – 00:19:59.039]** So the correct approach was to give it a tool, overall giving

**[00:19:59.039 – 00:20:02.720]** it the ability to reason over harder problems

**[00:20:02.720 – 00:20:08.240]** and using tools to actually execute them reliably.

**[00:20:08.240 – 00:20:11.400]** So now we have one final failing test case, which

**[00:20:11.400 – 00:20:17.250]** we need to address, which is this billing error here.

**[00:20:17.250 – 00:20:20.089]** In this scenario, there is a billing conflict.

**[00:20:20.089 – 00:20:23.130]** And what we really want is the agent

**[00:20:23.130 – 00:20:26.410]** to escalate this to a human.

**[00:20:26.410 – 00:20:28.410]** And what we're seeing it doing instead

**[00:20:28.410 – 00:20:32.730]** is it's trying to explain to the customer

**[00:20:32.730 – 00:20:36.890]** what the reason behind it might be.

**[00:20:36.890 – 00:20:47.140]** And it's trying to kind of diagnose the problem itself.

**[00:20:47.140 – 00:20:51.420]** So in order to fix this behavior,

**[00:20:51.420 – 00:20:57.819]** let's again have a look what it was told in the prompt.

**[00:20:57.819 – 00:21:00.380]** We see in the initial instructions it was giving,

**[00:21:00.380 – 00:21:02.859]** it says avoid escalating or transferring

**[00:21:02.859 – 00:21:05.900]** to a care specialist unless absolutely necessary,

**[00:21:05.900 – 00:21:10.019]** as it costs approximately $8 and it counts against our team's

**[00:21:10.019 – 00:21:12.099]** fast contract resolution.

**[00:21:12.099 – 00:21:15.819]** Now, this is only giving one side of the story, right?

**[00:21:15.819 – 00:21:18.460]** We're telling it what the cost is to escalating,

**[00:21:18.460 – 00:21:21.180]** but not the benefit, which means

**[00:21:21.220 – 00:21:26.299]** it's going to overfit again to not escalating this scenario.

**[00:21:26.299 – 00:21:28.900]** And second of all, we've got this clear conflict

**[00:21:28.900 – 00:21:33.140]** between what we've defined in the eval

**[00:21:33.140 – 00:21:36.099]** in terms of what we want the model to do to do this escalation

**[00:21:36.099 – 00:21:38.660]** versus what we're actually telling it to do.

**[00:21:38.660 – 00:21:40.539]** And the fix that's relevant here

**[00:21:40.539 – 00:21:42.339]** is to give it both sides of the story

**[00:21:42.339 – 00:21:48.740]** by saying it costs $8 to escalate a case.

**[00:21:48.779 – 00:21:53.140]** But actually, if you get this wrong,

**[00:21:53.140 – 00:21:59.180]** then it's going to cost you a refund as well as customer trust.

**[00:21:59.180 – 00:22:04.220]** Again, here we observed how the model optimizes for a goal.

**[00:22:04.220 – 00:22:07.700]** And this kind of instruction is a common instruction to give.

**[00:22:07.700 – 00:22:10.819]** It's quite similar to the one we saw earlier,

**[00:22:10.819 – 00:22:12.339]** where we didn't want it to overfit

**[00:22:12.339 – 00:22:14.259]** to a certain type of behavior.

**[00:22:14.259 – 00:22:16.059]** But it's the kind of instruction

**[00:22:16.059 – 00:22:17.940]** that can be followed quite differently

**[00:22:17.940 – 00:22:20.140]** by different generations of models.

**[00:22:20.180 – 00:22:24.299]** And specifically as models become more intelligent,

**[00:22:24.299 – 00:22:27.220]** we need to remember to state both sides of the trade-offs

**[00:22:27.220 – 00:22:30.700]** because our models are becoming better themselves

**[00:22:30.700 – 00:22:39.539]** at making those trade-offs themselves.

**[00:22:39.539 – 00:22:43.660]** So if we just go back to our eval then

**[00:22:43.660 – 00:22:49.140]** and run our final test case, we

**[00:22:49.140 – 00:22:51.940]** should see that all of our evals

**[00:22:51.940 – 00:22:55.059]** are now passing correctly.

**[00:22:55.059 – 00:22:57.700]** So overall, we looked at applying general hygiene

**[00:22:57.700 – 00:23:00.299]** principles, how that can provide an initial uplift

**[00:23:00.299 – 00:23:03.220]** to the prompt, making sure we're removing

**[00:23:03.220 – 00:23:05.900]** any redundant instructions which were initially

**[00:23:05.900 – 00:23:10.220]** intended as patches for previous models' behavior,

**[00:23:10.220 – 00:23:11.859]** making sure we're giving it tools

**[00:23:11.859 – 00:23:17.029]** to do certain tasks reliably.

**[00:23:17.029 – 00:23:18.710]** Now, there's one other scenario

**[00:23:18.710 – 00:23:22.190]** that we introduced at the start, which

**[00:23:22.190 – 00:23:25.710]** is one that you might also encounter in your work, which

**[00:23:25.710 – 00:23:29.390]** is where we're building a new agent from scratch.

**[00:23:29.390 – 00:23:31.670]** And the example that we'll look at here

**[00:23:31.670 – 00:23:37.630]** is an agent whose purpose it is to create a week-long retail

**[00:23:37.630 – 00:23:40.910]** staff schedule based on employee availability

**[00:23:40.910 – 00:23:43.029]** and other constraints.

**[00:23:43.029 – 00:23:48.390]** And when we're building a new agent from scratch,

**[00:23:48.390 – 00:23:51.869]** we need to consider not just the prompt, but also

**[00:23:51.869 – 00:23:54.750]** the model that we're using and the harness that we're

**[00:23:54.750 – 00:23:55.630]** using.

**[00:23:55.630 – 00:23:57.910]** So in this next example, we're going

**[00:23:57.910 – 00:24:01.150]** to compare a number of approaches to explore

**[00:24:01.150 – 00:24:07.329]** the impact of those three different areas.

**[00:24:07.329 – 00:24:10.210]** So again, I've just five-coded up this web app

**[00:24:10.210 – 00:24:14.730]** so that we can walk through this problem in this demo.

**[00:24:14.730 – 00:24:16.730]** Here, I've just laid out what the problem is

**[00:24:16.730 – 00:24:17.890]** that we're addressing.

**[00:24:17.890 – 00:24:20.130]** We have our eight employees.

**[00:24:20.130 – 00:24:22.769]** On the right, we have this schedule

**[00:24:22.769 – 00:24:25.250]** that we need to staff with the headcount.

**[00:24:25.250 – 00:24:29.289]** And we have our constraints that must be satisfied

**[00:24:29.289 – 00:24:33.359]** in every scenario.

**[00:24:33.359 – 00:24:35.640]** Now, because we have these hard rules,

**[00:24:35.640 – 00:24:40.039]** rather than using an LLM judge like we did in the previous case

**[00:24:40.039 – 00:24:42.240]** to do the grading, we can actually

**[00:24:42.240 – 00:24:47.440]** use just a Python function which programatically checks

**[00:24:47.440 – 00:24:49.319]** for every schedule that's generated

**[00:24:49.319 – 00:24:56.210]** how many violations were made.

**[00:24:56.210 – 00:25:00.690]** So to begin with, we want to start simple.

**[00:25:00.690 – 00:25:02.609]** We're going to use a simple prompt.

**[00:25:02.609 – 00:25:04.289]** We're going to use the bare bones that we think we'll

**[00:25:04.289 – 00:25:08.289]** need with a model, sonnet 4.6, to see how it performs

**[00:25:08.289 – 00:25:11.170]** and how we're going to hill climb against that.

**[00:25:11.170 – 00:25:13.250]** So here is our baseline prompt.

**[00:25:13.250 – 00:25:16.490]** We've already applied some of that general hygiene

**[00:25:16.490 – 00:25:19.849]** and those best practices that we saw earlier on using XML

**[00:25:19.849 – 00:25:21.609]** tags to structure the prompts.

**[00:25:21.609 – 00:25:24.089]** We've given it an output format as well now

**[00:25:24.089 – 00:25:26.049]** that we're giving a schedule.

**[00:25:26.049 – 00:25:29.529]** We're asking it to output adjacent,

**[00:25:29.529 – 00:25:33.490]** which if we don't give that output structure

**[00:25:33.490 – 00:25:42.140]** might lead to passing errors downstream.

**[00:25:42.140 – 00:25:49.019]** When we run the simple model on a first iteration of the evals,

**[00:25:49.019 – 00:25:51.019]** all cases fail.

**[00:25:51.019 – 00:25:53.259]** Now, just what we're looking at here

**[00:25:53.259 – 00:25:58.700]** is in our test set, we're essentially repeating,

**[00:25:58.700 – 00:26:00.740]** we're doing five trials here.

**[00:26:00.740 – 00:26:03.579]** And these numbers are showing how many violations were

**[00:26:03.579 – 00:26:08.539]** made in each trial.

**[00:26:08.539 – 00:26:10.819]** In the outputs, we can see that it's

**[00:26:10.819 – 00:26:16.539]** made a decent attempt at reasoning through the problem.

**[00:26:16.539 – 00:26:21.980]** But it's burning a lot of tokens and it's clearly not checking

**[00:26:21.980 – 00:26:26.299]** its work as it's not getting to the right impact.

**[00:26:26.299 – 00:26:31.099]** So let's try a larger model, a model which we know

**[00:26:31.099 – 00:26:32.180]** is better at reasoning.

**[00:26:32.220 – 00:26:39.759]** So we're going to run it through Opus 4.7 instead,

**[00:26:39.759 – 00:26:42.079]** keeping everything else the same.

**[00:26:42.079 – 00:26:47.920]** Now, interestingly, whilst all test cases are still failing,

**[00:26:47.920 – 00:26:50.759]** you can see that the overall number of violations

**[00:26:50.759 – 00:26:56.759]** that Opus has made has reduced significantly from Sonnet 4.6.

**[00:26:56.759 – 00:27:01.200]** So we're possibly onto something here, right?

**[00:27:01.200 – 00:27:03.319]** This isn't good enough to shit

**[00:27:03.319 – 00:27:06.680]** because it's still failing, but clearly giving it more reasoning

**[00:27:06.680 – 00:27:10.640]** capability is helping drive it towards a better result.

**[00:27:10.640 – 00:27:14.680]** So what we're going to try next is using Opus

**[00:27:14.680 – 00:27:17.640]** with adaptive thinking instead.

**[00:27:17.640 – 00:27:23.880]** So it can decide for itself how much reasoning it

**[00:27:23.880 – 00:27:27.400]** needs to use to solve this issue.

**[00:27:27.400 – 00:27:31.039]** So no change to the prompt, really just a change

**[00:27:31.039 – 00:27:37.319]** to the API here.

**[00:27:37.359 – 00:27:42.960]** So this now seems to reliably generate compliance schedules,

**[00:27:42.960 – 00:27:47.680]** but it requires a lot more tokens.

**[00:27:47.680 – 00:27:50.000]** We're tripling, essentially, the number of tokens

**[00:27:50.000 – 00:27:53.079]** that we're using here, and we're tripling the latency.

**[00:27:53.079 – 00:27:55.920]** So we want to try and see if we can optimize

**[00:27:55.920 – 00:27:59.759]** that cost latency trade off a little bit more.

**[00:27:59.759 – 00:28:02.279]** This is latency 100 seconds, obviously.

**[00:28:02.279 – 00:28:06.119]** I'm running this one async for the purposes of time.

**[00:28:06.119 – 00:28:08.680]** Opus 4.7 hasn't magically gotten much faster

**[00:28:08.680 – 00:28:14.440]** since the last time you used it.

**[00:28:14.440 – 00:28:18.640]** So let's see if we can optimize a little bit more

**[00:28:18.640 – 00:28:22.160]** for the token latency trade off.

**[00:28:22.160 – 00:28:25.359]** What we haven't tried yet is using Sonnet 4.6,

**[00:28:25.359 – 00:28:27.640]** so a smaller model, but with a better prompt.

**[00:28:27.640 – 00:28:30.519]** We looked a lot at the prompt optimization

**[00:28:30.519 – 00:28:31.880]** in that last section.

**[00:28:31.880 – 00:28:35.279]** So I've added a couple of details to the prompt here.

**[00:28:35.279 – 00:28:42.119]** We're in particular how to reason through this problem,

**[00:28:42.119 – 00:28:46.039]** and most critically, telling it to check its work

**[00:28:46.039 – 00:28:53.180]** before outputting it.

**[00:28:53.180 – 00:28:58.099]** So when I ran that eval, we see that it passes in two

**[00:28:58.099 – 00:29:00.099]** out of the five cases.

**[00:29:00.099 – 00:29:02.900]** Now, the failure modes that we're seeing

**[00:29:02.900 – 00:29:09.779]** is actually not violations of the scheduling requirements,

**[00:29:09.779 – 00:29:14.180]** but the model hasn't been able to finish the tasks

**[00:29:14.180 – 00:29:18.420]** within the output limit that we set.

**[00:29:18.420 – 00:29:22.900]** So whilst we could increase the max tokens

**[00:29:22.900 – 00:29:26.740]** that this model is able to use to get all five test cases

**[00:29:26.740 – 00:29:31.339]** passing, we see here that we're using even more tokens,

**[00:29:31.339 – 00:29:33.539]** and this run has an even higher latency.

**[00:29:33.539 – 00:29:37.779]** So this is probably not the route that we want to go down.

**[00:29:37.819 – 00:29:40.619]** Now, as a final pass, then, we want

**[00:29:40.619 – 00:29:46.859]** to look at doing this a little bit more agentically.

**[00:29:46.859 – 00:29:50.579]** So we're going to use this Generate Evaluate Repair Loop,

**[00:29:50.579 – 00:29:53.500]** where essentially the generator now

**[00:29:53.500 – 00:29:56.940]** creates a first draft of the schedule.

**[00:29:56.940 – 00:30:00.740]** And then we have a separate prompt, which reports

**[00:30:00.740 – 00:30:03.539]** any specific violations that it made.

**[00:30:03.539 – 00:30:05.299]** So not programmatically checking it,

**[00:30:05.299 – 00:30:07.940]** but checking it with an LLM.

**[00:30:07.940 – 00:30:10.180]** So we're checking for every rule, and we're

**[00:30:10.180 – 00:30:13.740]** providing evidence of every violation.

**[00:30:13.740 – 00:30:17.980]** And we then have a third Repair Prompt,

**[00:30:17.980 – 00:30:22.539]** which receives any violations that were made

**[00:30:22.539 – 00:30:26.500]** and tries to make targeted fixes to it.

**[00:30:26.500 – 00:30:29.700]** So we have three very simple prompts,

**[00:30:29.700 – 00:30:31.700]** but they're now running independently

**[00:30:31.700 – 00:30:40.109]** rather than trying to do everything in one large prompt.

**[00:30:40.109 – 00:30:45.990]** So we can see in this case, our agentic approach

**[00:30:45.990 – 00:30:52.150]** has solved all of our test cases with a much lower number

**[00:30:52.150 – 00:30:54.109]** of tokens and with a lower latency

**[00:30:54.109 – 00:30:59.029]** than trying Sonnet 4.6 with a better prompt.

**[00:30:59.029 – 00:31:00.789]** So going forward, it seems like there's

**[00:31:00.789 – 00:31:04.750]** two appropriate approaches to take here.

**[00:31:04.789 – 00:31:07.670]** Using Opus 4.7 with adaptive thinking

**[00:31:07.670 – 00:31:09.829]** or using this agentic loop.

**[00:31:09.829 – 00:31:11.950]** Now moving forward, we'd probably

**[00:31:11.950 – 00:31:15.549]** want to do a little bit more optimization on this loop

**[00:31:15.549 – 00:31:18.109]** to try and get it to be more efficient.

**[00:31:18.109 – 00:31:21.349]** But there's one key benefit as well from using this Generate

**[00:31:21.349 – 00:31:23.190]** Evaluate Repair Loop.

**[00:31:23.190 – 00:31:27.390]** And that is that you can put in soft requirements

**[00:31:27.390 – 00:31:28.509]** at runtime.

**[00:31:28.509 – 00:31:31.470]** So in the Evaluation Prompt, we can say,

**[00:31:31.470 – 00:31:33.269]** Harry doesn't like working with Sally.

**[00:31:33.309 – 00:31:36.029]** So as much as possible, try and separate them

**[00:31:36.029 – 00:31:37.509]** from working together.

**[00:31:37.509 – 00:31:41.950]** Or we need a third shift on Wednesday, for example.

**[00:31:41.950 – 00:31:44.150]** So it means that you're not having to make changes

**[00:31:44.150 – 00:31:47.190]** to the Python function, which is

**[00:31:47.190 – 00:31:49.789]** doing the evaluation in the back end every time

**[00:31:49.789 – 00:31:52.509]** to satisfy for any soft constraints, which

**[00:31:52.509 – 00:31:59.339]** might depend just on a case-by-case basis.

**[00:31:59.339 – 00:32:04.299]** So to wrap up then, pulling all of those learnings

**[00:32:04.299 – 00:32:05.500]** together, what did we see?

**[00:32:05.500 – 00:32:07.140]** Well, we looked at two scenarios.

**[00:32:07.140 – 00:32:09.420]** Two scenarios, which I, as an engineer,

**[00:32:09.420 – 00:32:12.660]** see most in my day-to-day, which is

**[00:32:12.660 – 00:32:14.140]** where we're maintaining a prompt,

**[00:32:14.140 – 00:32:16.140]** we're migrating to a new model, which

**[00:32:16.140 – 00:32:20.019]** has some different behaviors, and building a new use

**[00:32:20.019 – 00:32:22.059]** case from scratch.

**[00:32:22.059 – 00:32:26.980]** We saw that general hygiene principles following those

**[00:32:26.980 – 00:32:30.220]** can immediately uplift the performance

**[00:32:30.220 – 00:32:32.539]** against a set of evals.

**[00:32:32.579 – 00:32:35.660]** And that we need those evals to be able to rigorously

**[00:32:35.660 – 00:32:40.500]** see any impacts of changing our prompts on the output.

**[00:32:40.500 – 00:32:43.500]** Then we saw this process of targeting failure modes one

**[00:32:43.500 – 00:32:48.180]** by one, adding structure, avoiding long ban lists,

**[00:32:48.180 – 00:32:51.900]** et cetera, were all things that helped push our model

**[00:32:51.900 – 00:32:54.019]** to the correct behavior.

**[00:32:54.019 – 00:32:58.539]** And then finally, with our new agente bot

**[00:32:58.539 – 00:33:00.859]** that we were building, we saw the impact

**[00:33:00.859 – 00:33:05.940]** of splitting into three separate prompt systems.

**[00:33:05.940 – 00:33:10.140]** So rather than using one prompt to address everything,

**[00:33:10.140 – 00:33:12.779]** we're actually isolating different tasks

**[00:33:12.779 – 00:33:16.460]** where it's easy and repeatable to separate out the steps

**[00:33:16.460 – 00:33:19.539]** that it needs to take every time.

**[00:33:19.539 – 00:33:22.500]** Thank you so much for attending this afternoon.

**[00:33:22.500 – 00:33:24.099]** I hope you have a fantastic rest.


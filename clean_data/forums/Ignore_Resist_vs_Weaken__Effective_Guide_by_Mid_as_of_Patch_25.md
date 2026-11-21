---
title: "Ignore Resist vs. Weaken & Effective Guide by Mid (as of Patch 2.5)"
source: "https://forums.dungeon-quest.com/t/ignore-resist-vs-weaken-effective-guide-by-mid-as-of-patch-2-5/13076"
category: "Forum Guide"
author: "Midlumer"
---

## Post #1 by Midlumer (2017-01-11)

Ok guys,

after a lot of inconclusive research about Ignore Resist, Weaken and Effective and how they play together/which is best, I decided to do the actual test to see which is which.
So I purged my Rogue from every complicated damage sources (basically used empty items), added Effective on a ring, used a second empty ring and did the same with Weaken and Ignore Resist.

----------

Then I went to Floor 2, put them on each after the other etc. and looked at the damage I dealt. Here are my results:

* **Effective works as written in the text.** Game-internally the usual weakness though is defined by -25% resistance (I'm pretty sure about that now, see calculations below). Therefore _it is not_ a damage increase of 25%, the damage output varies with the actual monster's resistance and can be way larger or in special cases also a lot less.
* **Ignore Resist IGNORES the monster's resistances**, as also already stated in countless other topics.
* **Weaken gives a xx% CHANCE TO DECREASE the monster's resistance by xx%**, as never correctly stated by anyone in this forum. If you reach 100%, Weaken triggers always.

This means that the Weaken text in the picture above and the Dictionary is not fully correct. How did I test that?

Well, I spawned a Greatly Resist Poison monster from a shrine and Weaken on. As you can see (in the picture above), I have ~80% of it. Now I changed the element of my bow from Arcane to Poison. The poison DoT triggered ~80% of the time Weaken with "high" damage, and 20% of the time triggers "low" damage.

----------

So, how do (or don't) all three work together? Here are my results:

* **Ignore Resist cancels out effects from Weaken and Effective.** Which means, if you use Ignore Resist, neither Weaken nor Effective increase the damage in any way and are useless. (Weaken appears on the screen though, Effective does not.)
* **Weaken and Effective work together.** No surprise there.

----------

_Mid, now could you please tell me which is better? Weaken, Weaken/Effective or Ignore Resist?_

----------

We all agree that killing Enslavers and Cartographers (or Epic, Legend and Mythic monsters) is the hard thing to do in the endgame. After I first put in some wrong info here (with totally wrong conclusions), the answer is not that easy. I tested again on a Shrine Monster (without Greatly Resist), see the damage values below:

1. 236 with nothing on
2. 472 with Ignore Resist (damage at 0% resistance)
3. 589 with Effective
4. 600 with Weaken
5. 954 with Weaken + Effective

My explanation is the following:

-> The monster resistance is therefore: 236/472 = 50%.
-> Effective changes the element to the monster's weakness at damage calculation (-25% monster resistance): 472 * (1 + 25%) = 589 damage.
-> Weaken reduces the monster's resistance by 77.3% (50% - 77.3% = -27.3%): 472 * (1 + 27.3%) = 600 damage.
-> Effective + Weaken yield a monster resistance of (-25% - 77.3% = -102.3%): 472 * (1 + 102.3%) = 954 damage.

* It seems like (crystal) Weaken is better than Ignore Resist, as long as its percentage supersedes the monster's resistance.
* Effective + Weaken is a killer combo, doubling damage easily with 2 slots. I personally didn't know that, I always thought I'll take Ignore Resist and forget about it.
* Ignore Resist is the "cheap" option, ensuring your nominal damage. Crystal Weaken + Effective increase your average damage further (without Ignore Resist obviously); best would be 2x crystal Weaken + Effective (although I don't know if a minimum resistance exists for monsters).
* I still don't know what happens if the monster's usual weakness Element meets the Element of Greatly Resist Element, how great the corresponding resistance is.
* I don't know how the Ascendent (5) -62.5% resistance works, if it always reduces the resistances by 62.5% when Arcane hits or represents a 62.5% chance for 62.5% resistance reduction (which could very well be).

Hope I could help,

as always:

Best, Mid

PS: Please correct me where if you see something wrong.

## Post #3 by Midlumer (2017-01-11)

I did an additional test on floor 2 with an epic poison monster which had greatly resist poison + greatly resist shock (the "effective" element).

I found that its poison resist were ~87.5%, which I interpreted as 50% from resist poison + missing 50%*75% from greatly resist poison. Ice, Arcane and Fire Resists were ~10%, 10% and 0% respectively.

Light Resist resulted in around 63.8% without Effective but Lightning on Bow (I tried to attack without Debuff, but maybe some attacks had 12.5-25% Debuff I'm not sure). With Effective on, the Resistance seemed to be around 70.5%...
I have no idea how to interpret these Lightning percentages.

## Post #7 by Midlumer (2017-01-12)

http://forums.dungeon-quest.com/t/ignore-resist-vs-weaken-effective-guide-by-mid-as-of-patch-2-5/13076/5?u=midlumer

Well Sir, you did see the damage values right? An additional slot (Effective) and you more than double the damage in ~80% of the cases? And still deal ~20% more damage if effective coincides with Greatly Resist?

Either you didn't understand the matter or you are trolling

http://forums.dungeon-quest.com/t/ignore-resist-vs-weaken-effective-guide-by-mid-as-of-patch-2-5/13076/6?u=midlumer

Well, it's still in the Wiki (http://dungeonquest.wikia.com/wiki/Affixes) like that but that's wrong. It is exactly like I described it...
Because with the whole Ignore Resist/Weaken/Effective matter many people post things they heard somewhere but never verified that are just wrong.

The only thing I did not quite completely understand is how the internal monster resistances are calculated. But how Weaken etc. work is solid.

## Post #8 by Midlumer (2017-01-12)

http://forums.dungeon-quest.com/t/ignore-resist-vs-weaken-effective-guide-by-mid-as-of-patch-2-5/13076/4?u=midlumer

Well I don't know how the monster resistance is calculated if its weakness combines with Greatly Resist, but even if Effective doesn't help in these cases and you get 75% or even 87.5% monster resistance, 90% weaken yields the same damage as Ignore Resist.

I'll have an eye out for Immune monsters, but from what I've heard so far they are Immune to Freeze etc. (i.e. the elemental critical) and not to the elemental damage itself.

## Post #10 by Midlumer (2017-01-13)

Okay,

that's a valid point of view (Ignore Resist is cheap). Although Weaken if max does more damage than Ignore Resist in almost every case, since ~90% resistance is the maximum value encountered in monsters, and only rarely. With only Weaken 90%, one does 15% * 90% - 75% * 10% more damage against Greatly Resist monsters (if they don't have Resist on top of it), 90% * 90% more damage against 0% resistance monsters, and a whopping 115% * 90% + 25% * 10% against a monster with -25% resistance.
So Weaken if max >> Ignore Resist. And Effective is useless if one uses Ignore Resist.

## Post #17 by Midlumer (2017-01-24)

> Effective does not affect resistance. It gives a bonus 25% boost. If the enemy is immune to its own weakness, then 0*1.25=0.
>
> I suggest looking up my posts on effective.

No it does not effect the resistance (it changes the element to the usual weakness), but the usual weakness does! Therefore, Effective _does not_ increase the damage by 25% - that is definitely wrong!

If it would work like that, my observations would have been different.

> I tested again on a Shrine Monster (without Greatly Resist), see the damage values below:
>
>
> 236 with nothing on
> 472 with Ignore Resist (damage at 0% resistance)
> 589 with Effective
> 600 with Weaken
> 954 with Weaken + Effective
>
>
> -> The monster resistance is therefore: 236/472 = 50%.-> Effective changes the element to the monster's weakness at damage calculation (-25% monster resistance): 472 * (1 + 25%) = 589 damage.-> Weaken reduces the monster's resistance by 77.3% (50% - 77.3% = -27.3%): 472 * (1 + 27.3%) = 600 damage.-> Effective + Weaken yield a monster resistance of (-25% - 77.3% = -102.3%): 472 * (1 + 102.3%) = 954 damage.

This is exactly what happens. The interaction with Weaken is consistent with -25% monster resistance. Otherwise the damage values would be different with Weaken+Effective together.

600*1.25 would be 750, not 904.

Edit: although I still don't know what happens if the "weak" resistance gets resistance because it is an epic monster.

Oh, and while you're at reporting bugs :relaxed::

http://forums.dungeon-quest.com/t/equality-bug-mythic-skilled-bug/13075?u=midlumer

Equality is bugged somehow, and Skilled Mythic does not show in the damage screen.

## Post #20 by Midlumer (2017-01-24)

http://forums.dungeon-quest.com/t/ignore-resist-vs-weaken-effective-guide-by-mid-as-of-patch-2-5/13076/18?u=midlumer

Okay, I got Skilled/Equality then, thank you  must have overread Equality's description in the dictionary.

But still, Effective gives you a 25% boost if you don't use Weaken, Ignore Resist, you use a different element than the monster's weakness (otherwise damage would be the same) and it has no resistances on its weakness.

That is a lot of ifs. Of course I know Effective does not change the resistances of the monster. But the damage increase with Effective works _through_ the monster's resistances.

The plain 25% boost you talk about is fairly correct, because with Ignore Resist, Effective doesn't increase the damage. With Weaken, it didn't increase the damage by 25%, but far more. If the description is indeed correct and it just changes the attack's element upon damage calculation, it all depends on the resistances of the monster.
And the **monster's weakness** _must_ be realized via its resistance, why else would Effective show no effect on my damage if the monster has resistances against its weakness?
I don't see Effective working with Ignore Resist, and I see Effective adding >50% damage on top of Weaken (of course again, depending on the resistance setting).
If I'm wrong with my conclusions, the damage calculation would be heavily bugged or very very complicated, in an uncomprehensive way.

On that matter, if a monster is immune, does it have 100% resistance? Can that be reduced to 10% resistance with Weaken? And, is 100% the maximum resistance or could it be higher internally, say 150%?

http://forums.dungeon-quest.com/t/ignore-resist-vs-weaken-effective-guide-by-mid-as-of-patch-2-5/13076/19?u=midlumer

Effective + Weaken, if indeed the immunity of monsters can be broken by Weaken.

## Post #26 by Midlumer (2017-01-30)

> What are you talking about? Watch vid below. The monster has Greatly Resist Ice.

Once I find time, I will answer to this. Currently very busy with work/private life... So when I have ~2h or so I'll probably make a video too.

## Post #29 by Midlumer (2017-02-08)

> Ignore Resist makes you deal the same damage regardless of the Monster's resist.Effective is basically 1.25x DMG assuming the monsters don't resist their own weakness.
>
> It all depends on your build and whatever you are farming.

Okay once again, Effective does not work with Ignore Resist and is not an 25% increase in damage  watch the video below:

https://www.youtube.com/watch?v=qZsgtvB2jFo&ab_channel=Midlumer

I finally found time to make the video ;)

## Post #32 by Midlumer (2017-02-08)

You are welcome :) here my 2nd video:

https://www.youtube.com/watch?v=mnJ3xwIEPwg&ab_channel=Midlumer

The last sentence of course references my first post, it's not in the video. Of course if you attack with your normal attack (and the monster has no resistance against your normal attack) and put on Effective (and the monster has no resistance against it's usual weakness) you get an increase of 25% in damage (I sincerely believe that the monster has -25% resistance in that case).
But in all other cases, you get varying damage values, depending on the monster's resistance.

The only bug related thing to changing equipment I witnessed there is that DoT stops if you put on Ignore Resist. But just to be sure, I compiled 10 damage values without changing any equipment during the process (just once to take off the Effective Ring between the two runs):

As you can see, there is virtually no difference; Ignore Resist cancels the effect on damage of Effective, since the monster's resistances are being ignored.

Edit:

> As you can see in my video, effective + ignore resist is 1.25x your NORMAL attack DMG. I will have to look into the DoT mechanics when I get a chance.

In your video you have Druidic and HP Regen. Isn't Ice also a DoT in a way? Because then you increase your damage with Druidic  (Strength and Intelligence would then also add damage, if you have points in those).

## Post #33 by Midlumer (2017-02-08)

> On Wizard, if I have say prismatic/ascended/elements or any element changer while effective mythic is equipped. will Amplify talent be useless? since the only debuff that would work is the effective element against mobs

Sorry m8, I overread you earlier :) well Amplify increases damage for each DoT on enemy, so since Effective only changes the element on damage calculation but not the type of DoT (enemies are still poisoned, slowed etc.) it should increase the damage the same way it does without Effective.

## Post #35 by Midlumer (2017-02-08)

> You are using DoT mechanics to test this right?

Yes I did. But since you still don't believe me, let's do this right. Next video without sound, not alone here  okay the I did the following:

* Change element to Arcane,
* ignore all critical attacks,
* 31 attacks with Ignore Resist - without Effective,
* 32 attacks with Ignore Resist - with Effective.

https://www.youtube.com/watch?v=Nw_X_5_PsyI&ab_channel=Midlumer

Calculating the averages:

No difference at all.

I know that you don't like to be wrong, but you are  Ignore Resist cancels out Effective. Noticeable as well because of the missing "Effective" word, it doesn't appear (in your video neither).

## Post #37 by Midlumer (2017-02-09)

> I don't mind being wrong. Your results show something different from mine as seen in my vid. I clearly still do 1.25x my damage with ignore resist and effective in that vid. I'll have to look into this in more detail. Thank you very much for your thorough investigation!

Thank you! I really like your attitude, it is very nice to discuss with somebody who is actually interested in the details and does not wave his hand, leaving a one-liner saying "it's like this" without testing or explaining.

I did watch your video a lot of times and I couldn't find any damage modification that pushes the damage above the shown values. But then again, it is really easy to miss some damage modification in DQ... That is also the reason why I stripped my char completely for the tests.

I'm still convinced the damage increase in your video must be from something else since the word "Effective" does not appear on screen and my tests are congruent with Effective not working with Ignore Resist.

Maybe you could consider for further tests:

* Switch damage to Arcane to have no elemental effect on the monster,
* have a switch-out for your Effective Ring, and compare directly Effective/no Effective,
* compare the average damage values, not the maximum damage.

Your tests rely on the assumption that the screen damage on your Stats page is also the damage you deal. What happens if you take off Effective, does the damage stay in range of the Stats page or does it go above also? Maybe try with a clean ring, and one with only Effective on it to be sure.

PS: Of course you are correct, Druidic should only affect Poison DoT

## Post #40 by Midlumer (2017-02-10)

http://forums.dungeon-quest.com/t/ignore-resist-vs-weaken-effective-guide-by-mid-as-of-patch-2-5/13076/39?u=midlumer

Sure, I'm pleased to hear that it's that useful :)

## Post #43 by Midlumer (2017-02-10)

> So, who was right?What's the bug with Weaken and is the fix going to nerf it?Can you update the OP with the final info?

My tests back up my first post (modified it a bit, in clearer wording). Effective + crystal Weaken is a great combination that is better than Ignore Resist in all cases I can imagine. Essentially one should use 2x crystal Weaken, to eliminate the chance in Weaken and to push damage a lot further.
The bug with Weaken is that it still states a Chance. I think a fix will eliminate the Chance and make Weaken even better, since then it would be a simple resistance reduction.

## Post #44 by Midlumer (2017-02-10)

Basically the "cheap" option is Ignore Resist, but as you go maximizing the damage of your build you should go for 2x Weaken + Effective.

As I see it, the damage increase per slot is a lot better than with critical strikes, but I am still to write a full guide on damage maximization (when I find enough time).

## Post #49 by Midlumer (2017-02-12)

> this theory hasnt been explored thoroughly. when you equip effective mythic, you will never proc any elemental critical. as i was told that having effective with poison cloud will proc a poison cloud varying elements. but being the case, having effective will remove your ability to proc elemental critical. i dunno if its intended or a bug

Well I don't know exactly what you're telling me here. I tested it thoroughly, and it is how I described it. So did you test that you don't ECrit with Effective? Or do you just think you won't ECrit?

## Post #51 by Midlumer (2017-02-14)

> i was told effective will proc elemental crit with a different element, or element prior to what will be effective to the mob. just spent an entire day building a set for this, and got disappointed. i'm talking about 50+obsidians, 200+rubies, amethysts and more. to no avail that it would be effective

Sorry to hear that, who told you this? Effective changes the element _only upon damage calculation_, I didn't check it but I'm pretty sure that freeze/cloud/paralysis etc. work normally and only when the damage is applied it'll be changed to another element.

Remember: Always test. There is a lot of false/contradicting info wandering around this forum - if you want to know if something works test it in small, on low floors.

## Post #54 by Midlumer (2017-02-14)

What part of what Clogon wrote is wrong now?

## Post #56 by Midlumer (2017-02-17)

http://forums.dungeon-quest.com/t/ignore-resist-vs-weaken-effective-guide-by-mid-as-of-patch-2-5/13076/55?u=midlumer

When I find time I'll have a look into this.

## Post #57 by Midlumer (2017-04-24)

Please refer to the new (correct) guide:

http://forums.dungeon-quest.com/t/weaken-vs-ignore-resist-guide-including-effective-3-0/15162

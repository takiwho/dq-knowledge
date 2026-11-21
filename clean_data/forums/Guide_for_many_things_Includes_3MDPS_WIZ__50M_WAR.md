---
title: "Guide for many things (Includes 3M+DPS WIZ & 5.0M+ WAR)"
source: "https://forums.dungeon-quest.com/t/guide-for-many-things-includes-3m-dps-wiz-5-0m-war/315"
category: "Class Builds"
author: "system"
---

## Post #1 by system (2013-12-10)

This post will grow as I explore more Wizard build options and Affixes. Questions and input alike are welcome!

This post is outdated and will be revised when I have time; I feel it is more important to leave it as is because it's sufficient, even though outdated, and the completion of the dictionary would be more useful at this moment.

Note: I very much enjoy helping find possible errors in DPS calculations, and want to do my best as a player to help the development team find things they may have overlooked to help improve quality of the game; I am not a tester, or associated in any way with the developers other than conversing and suggesting possible minor issues with the game.

EDIT: I am now a tester.

RECENT CHANGES: (1/6/14)
- Added teleport wizard build, a viable build for killing and MF at floors 100+
- Haven't really updated this in a while, but i'll get around to it. Tomorrow is my day off of work for once! =D
Contents:
1. Text guides
a DPS
b MF
c re-rolling and cost efficiency
2. Video guides
3. Future info I want to add

Text guides

EDITED:: I posted inaccurate info on DPS, based on disenchanted values, and misunderstanding of the DPS damage formula I was given. I will post the formula for DPS based on what I was provided with in chat by SteigerBox sometime tonight (12/11/13). I will continue to post some info on what I find, but keep in mind that I am just a player and enjoy sharing what I find. Thanks SteigerBox!

> Multipliers:
>         Gauntlet = 1.25
>         Staff = 1.5
>         Sword = 2
>         Wand = 1.5
>
>         Axe = 2.5
>         Sword = 1.5
>         Hammer = 1.5
>         Lance = 5.5

Where I went wrong:On wizard weapons, as you can see, I actually accidentally mistook two variables as 1 (atk/sec*weapon multiplier), which turned out to be the values I listed, with the exception of the wand (1.75*1.5= 2.625, I had 2.63, and found it based on avg DPS (DPS displayed/((min+max)/2, DPS displayed varies slightly due to rounding though)). However, +Damage affix does still add damage to the weapon based on what I previously posted (4.5*+2000 damage affix would yield 9000 DPS to wand, but more if ATK SPD affix were to be involved). I will explore affixes more in depth and put it in the unverified section that follows this.)

> Here's the base damage, increased attack speed, and animation speeds:
>
> Gauntlet
> Base Damage = 64
> + Attack Speed = 0
> Animation Speed = 40
>
> Staff
> Base Damage = 45
> + Attack Speed = 10
> Animation Speed = 40
>
> Sword
> Base Damage = 30
> + Attack Speed = 20
> Animation Speed = 40
>
> Wand
> Base Damage = 27
> + Attack Speed = 60
> Animation Speed = 40
>
>
> Axe
> Base Damage = 26
> + Attack Speed = 15
> Animation Speed = 40
>
> Sword
> Base Damage = 24
> + Attack Speed = 0
> Animation Speed = 18
>
> Hammer
> Base Damage = 110
> + Attack Speed = 0
> Animation Speed = 82
>
> Lance
> Base Damage = 30
> + Attack Speed = 20
> Animation Speed = 110
>
> And the damage scaling formula:
> Weapon Damage = (Base Damage + ( Base Damage * (Item Level*0.25) )) * math.max ( 1, Item Level/20 )

The formula gives an average damage of the weapon. To find this value take ((minimum damage value + maximum damage value)/2). This formula does not account for +damage affix, etc. It only accounts for the base weapon DPS. This number will be multiplied by # of attacks/second, and the weapon multiplier to get weapon DPS value.

i.e. Steiger's Fortune (does not have any + damage affixes on it). Lv 100; Min Dmg = 2925, Max Dmg = 4875; Weapon damage = (2925+4875)/2 = 3900; Weapon damage = (30 + (30 * (100 * 0.25)))* math.max (1, 100/5) = 3900; math.max will take the highest value, so if item level/20 is less than 1, then it will use 1 as the multiplier. 2.00 is coincidentally the number of atks/sec AND the multiplier, so take average damage per second and multiply it by these two values to find weapon DPS. Stieger's Fortune DPS value: 2.00*2.00 = 4, 3900*4 = 15600 DPS. Important note: if you have +% atk speed, then you need to factor that into your damage calculation for DPS; 2.00 = atk speed, but if +15%atk speed affix, then (2.5*.15)+2.0 = Atk Speed. In this case; 2.0 + 0.375 = 2.375; 2.375*2*3900 = 18525; as you can see, with the flaw in atk speed calculations, the Lance of the warrior would heavily take a benefit from max atk speed (+60%). 60% atk speed on the lance = +1.5 atks/sec, which translates to 2.23*5.5 = over 12... (30+(30*25))*5 = 3900, times 12.3, = 47,833. Obviously the lance has THE highest damage potential in the game right now.

Unverified section:

+DPS based on power stat: Seems to be a flat rate, separate from that of which is applied to stat page DPS from the weapon damage. Also seems to be affected by attack speed, as well as the weapon multiplier. Empower affects DPS here as well.

+DPS based on weapon damage: Focus affects this, as well as plague if using a poison damage weapon. Many other things affect this, and I will work on understanding them.

Affixes:
+%ELEMENT or ARCANE damage:
(DPS provided by power + Weapon DPS) * (1+%Element dmg/100) * (1+%Challenge bonus Element Damage/100))

In English: Power DPS and Weapon DPS are separate, and affected by different mechanics. +%Element affix stacks multiplicatively with +%Element from challenge bonus, and these are applied after all other affixes take effect (possibly multiplied once more by affixes such as glass cannon, blood magic, etc. ; I will check this out soon).
*Note that to make use of +%Element damage, equipment must share the element of that of the main-hand.

+%ATK SPD: (base # of atks/sec + (2.5* (1+%ATK SPD/100) - 2.5))
Currently, +%ATK SPD affects #of atks per second improperly on stat page. The formula should actually be (base # of atks/sec + (base# atks/sec * (1+%ATK SPD/100) - base# atks/sec), not sure if the resulting # of atks/sec is what is multiplied with the weapon multiplier.

+ Bolt Chance: Appears to actually reduce DPS on a weapon. Exact value unknown, but my best guess is by roughly 25% for +1 bolt chance, Further research is needed to find the reduction by +2 bolt chance, but I'll be working on it.

MF:
               100% - Challenge completion bonus;
                300% - Equipment (if all have luck maxed at 50%)
                75%  - Shrine boost
                100% - Luck boost purchase
                0 to 175% from difficulty
                Total possible: 750% (650 w/o Luck boost purchase, but you might as well to remove those ads right?)
                For beginners, ignore this stat until roughly floor 50 or 60... the rolls for the stat are usually low in the                                  beginning, but once the ball gets rolling, you'll see drastic differences in the rarity as well as affixes of items. In my experience, higher end luck means higher chance of multiple epic affixes. That can translate to amazing gear on re-rolls, OR some good ol' fashioned gold... which you need to re-roll things... lol and lots of it... if you're a perfectionist like me... hahaha.
               Adept: For those of you who are already on floor 100+ though, I'd just hunt for items right now that have the epic luck affix, then enchant it from there and re-roll it till you hit 50% luck. Once that's done, you'll notice the difference between 100% luck (from challenge bonus) and 200 to 400% luck.
               Seiger's Fortune: Item drop rate is only affected on mobs, not bosses. Bosses seem to always drop between 4-6 items, and it seems that it's a set value. However, on magic, rare, and epic enemies, you may net extra drops per monster (5 magic monsters in a spawn, normally maybe 3 drop items... with it on, the chance that they drop 2 items increases, and if you get 2 items per 5 that spawn, that's 10 items, and at least 20k gold in your pocket) Another note on it though, it unfortunately doesn't work well on ignis, which is why my weapon of choice is still the gauntlet, even if he did manage to drop 9 items instead of 6 per kill (it takes FOREVER to kill him with orb and pierce...  ). But hey, get an item drop shrine with this weapon and you'll really be in the money... even with 4 bags, on floors 100+ I have to empty my bags 2 times... 100% increase in drop rate ain't a joke. Think of it as a luck/gold grind amplifier (spawn rate of magic or higher rarity enemies seems to be FAR higher on these floors). Against mobs, it's overall, a great weapon if you can supplement it's DPS with other equipment modifiers.
              Another note MF: Rate of obtaining items is going to be determined by 2 things: How quickly you traverse the areas, and how quickly you defeat the enemies. Teleport orb gives the wizard a huge upper hand in this case, both for gaining XP, and legends. The key is to find a balance to how quickly you can kill enemies and the difficulty level. You want to kill them effortlessly and quickly, so up the difficulty to the point where it barely affects your killing speed, and you'll have the most efficient setting for +MF/XP/gold per kill rate.
              See Also: Notable, at the end of cost efficiency when re-rolling/enchanting section, it gives a little more info if you're looking for specific legendaries

Re-rolling, enchanting, and cost efficiency

My method was simple for this, so that I wouldn't waste countless hours grinding gold:

Wand and Staff (main) and Orb and Bracer (offhand) (Floor 1): Go here, put it on difficulty 8 if you have around 400-600k DPS, and find a suitable base for what you want to construct. (i.e. look for affixes you prefer, and keep looking till you find at least 2 or 3 of the epic affixes on the desired weapon). I say go to floor 1 for 2 reasons: 1. It's a lot easier to kill enemies on high difficulty levels here and get a decent level 1 weapon for re-rolling. 2. It is FAR cheaper to enchant these items (100g per level, multiplied by base cost of adding enchantment per affix on weapon, this gets pricy when fizzling multiple times, or failing).

                Also, keep in mind that when you have a weapon with desired affixes on them, UPLOAD YOUR DATA to the DQ account. THEN IF IT FAILS (It'll happen often) or removes desired affixes on remove affix, then you can download your data, and have the gold you left off with, along with desired affixes that were on the weapon and you can continue to re-enchant for desired stats. - Now, to complete the item list for lowest level to obtain...

Sword and gauntlets, or tomes and skulls (floor 6): You can get these weapons at lower levels than the floor level (i.e. lv 5 or 4 gauntlet found at floor 6 would be cheaper to enchant/re-roll/disenchant than a lv 6 gauntlet)

Robes and Headgear: Lowest obtainable floor also 6, but having plague/focus/amplify/etc. on them is unlikely at that level. It is possible though, but a pain if you're looking for a specific one.

Rings and amulets (floor 31): although they are introduced in act 3, floor 11, they rarely have magnify/empower/etc. They are most easily found with those attributes on the next trip to act 3.

Notable: From my experience, items that are specific to an act on introduction are easier to find as legendary items in their respective acts. (i.e. swords with similar appearance of the legendary swords obsidian blade and seiger's fortune is common in act 4, and you don't see it before your first encounter with act 4 (floor 16), but seiger's fortune blade itself seems to drop more often in that particular act of any floor (16-20, 36-40, 56-60, 76-80, 96-100, etc.) if the rarity generator works as I suspect, then it rolls base item on drop first, then the rarity of that particular item, meaning that you'll find it easier if you encounter it's base item type more)

Video guides

1. Mob strategy: http://www.youtube.com/watch?v=1ujNWFo6ZuE&feature=youtu.be
2. Boss strategy: http://www.youtube.com/watch?v=PjCzB_T2Wg0&feature=youtu.be
3. 3.0M DPS & oddity of + to bolt chance subtracting DPS:
          https://www.youtube.com/watch?v=db37nySHODE
4. Luck Trick (Probably a bug): https://www.youtube.com/watch?v=3Kak9v6ehMM
--- Henchman will have a luck bonus (among other bonuses probably) based on last played difficulty as main character.
5. Teleport&MF build: Implemented to give you the fastest mob killing and item farming experience I know of at this point. It's fun watching gold fly everywhere when your drop rate is 100+ %
            https://www.youtube.com/watch?v=dwGyOmsjjkQ&feature=youtu.be

--Note: + to bolt chance seems to depreciate larger DPS values to a greater extent. It's hard to tell for sure because of different affixes, but 3.0M decreased to 2.03M by a weapon with almost double the DPS value is kinda fishy (same element/weapon type, as you will see in the video). I've tested this on disenchanted items as well. It's been noted that it'll be fixed in upcoming patches though. I am anxious to see how much that'll boost overall DPS... Some values may end up extending into the 4 or 5M ranges, especially if DPS of all mainhand spells/offhand spells end up on the stats page.

- Other videos I eventually want to compose: Wizard Legion build (# of summons amplified by boosts and overall DPS.... Seem's deadly), DPS experimenting with Skull offhand, and experimenting with the legendary bracer with glass cannon, high mana, low HP (Almost a complete opposite of the blood magic affix, using high mana and defense to kill enemies with a thorn-like ability).

WARRIOR DPS AFFIXES

As you can see, the affixes regarding talents are wizard talents, when I re-rolled, they changed to wizard talents, which means my DPS would actually be higher than displayed. When wizard talents are on warrior equipment, they have no effect.

Note: This took several hours of re-rolling, and after the fact as you can see, I am 1 decimal point off of capped attack speed. I gave up; The only talents that seem to matter for stat page DPS are Might and Stonecold, the ring with assault and amulet with wrath were just because they seem to be the more useful talents for high DPS.

Stats Page:

DPS displayed is without the shrine, with it is 5.30M

UPDATE: After tweaking my items, and using the shrine, I achieved 7.81M DPS, I will post my items here when I have time, I swapped out affixes for stonecold (without re-rolling, because it forces a wizard affix, so I did this at item level 100 with enchant) then I ignored the atk spd cap % and added more atk spd.

## Post #2 by system (2013-12-10)

bump ,,

## Post #3 by system (2013-12-10)

Ooh. Sweet guide,  commend the effort!

## Post #4 by system (2013-12-10)

Thanks primaeva! I will keep trying to update it as I go.

## Post #5 by system (2013-12-11)

Very awesome!  Thank you very much for all the effort!!

## Post #6 by system (2013-12-11)

Multipliers:
        Gauntlet = 1.25
        Staff = 1.5
        Sword = 2
        Wand = 1.5

        Axe = 2.5
        Sword = 1.5
        Hammer = 1.5
        Lance = 5.5

## Post #7 by system (2013-12-12)

Hey Steiger, I know not everyone will find this information as useful as some, but base damage and anim speed for each weapon(main-hand) would be nice too whenever you have time to post it.

## Post #8 by system (2013-12-12)

Thanks for the color code update!

Here are some of the key words that we use on youtube for our main trailer:
Mobile, RPG, ARPG, Android, iOS, Kindle, Shiny, Box, ipad, ipod, iphone, droid.

## Post #9 by system (2013-12-12)

Gauntlet
Base Damage = 64
+ Attack Speed = 0
Animation Speed = 40

Staff
Base Damage = 45
+ Attack Speed = 10
Animation Speed = 40

Sword
Base Damage = 30
+ Attack Speed = 20
Animation Speed = 40

Wand
Base Damage = 27
+ Attack Speed = 60
Animation Speed = 40

Axe
Base Damage = 26
+ Attack Speed = 15
Animation Speed = 40

Sword
Base Damage = 24
+ Attack Speed = 0
Animation Speed = 18

Hammer
Base Damage = 110
+ Attack Speed = 0
Animation Speed = 82

Lance
Base Damage = 30
+ Attack Speed = 20
Animation Speed = 110

And the damage scaling formula:

## Post #10 by system (2013-12-12)

You're the best Chris. Thanks man.

## Post #11 by system (2013-12-12)

np

## Post #12 by system (2013-12-14)

Could you explain, why you prefer gauntlet and orb over other items.

## Post #13 by system (2013-12-16)

I prefer gauntlet for twister, as it seems that it has a higher damage output for the enemies I'm targeting. However, orb has a similar effect, but does not reel in enemies. Also, orb appears to only hit certain bosses 1 time, instead of several times which yields a lower damage output. Comet doesn't seem to deal as high of damage, especially when dealing with bosses. Barrage and storm are viable for fighting bosses though, but I have no weapons with +50% luck affix that have high damage yielding affixes on them. My main goal is to decimate enemies as fast as possible while obtaining high quality loot. The three things that matter in obtaining loot/gold:
1. %magic find
2. Number of drops
3. Number of kills / time

Side note: I only prefer orb because of the Stieger's Fortune blade (+50% drop rate)

Finding the balance between difficulty levels helps with this. (I usually go with difficulty level 3 on floor 200 or 8 if grinding for low level weapons or gear for affix re-rolling)

## Post #14 by system (2013-12-16)

Is +50%Item drop or +50% luck  better/ more effective for farming?

## Post #15 by system (2013-12-16)

Definitely 50% drops. I'm not sure where the intersect lies, but 1% of drop quantity is definitely worth more than 1% quality -- speaking from generic RPG experience

## Post #16 by system (2013-12-27)

Keep in mind, this only applies if you choose to grind mobs instead of the final boss which I show how to do in one of the videos I posted. Bosses tend to drop 6 items regardless of drop rate, hence why I use twister in my video since orb is less effective vs bosses. Drop rate however, has a great effect on magic mobs and rare or epic enemies since they don't always drop 2 or more items each. So if grinding bosses, go for luck, if grinding mobs, what primaeva stated is absolutely true. (+50% items is better since you already have +100% luck from challenge bonus, after you pass 300% luck, you're straddling the line of diminishing returns.) In other words, think of drop rate as a luck multiplier (maybe not exactly, but definitely close...) i.e. if you normally have a 2% chance of legend, and you have + 300% luck, you have a 6% chance to get a legend... but if you get +100% drop rate, and you get 200 items instead of 100, you'll likely get 12 legends instead of 6. In this case it is almost as if you had 600% luck for the number of kills you got, hence why I say it is a luck multiplier.

From this, it can be derived that 1% drop rate is equal to 1% luck rate if luck starts at 0%, but as luck increases, drop rate becomes more and more effective.

In this case though you also get more gold from unwanted items, and drop rate applies also to gold piles. So the take home message: drop rate synergizes with both gold find AND luck, but seeing that gold per pile is rather small, the best method is in hunting and selling items.

## Post #17 by system (2013-12-31)

http://img.tapatalk.com/d/13/12/31/uryma8y5.jpgHi man, i see that u known a lot of this game, i have been playing it since beta and i wanna know how to equip better my mage xD its lvl 85 im over floor 180 and my dps its like 100k XD i play on difficulty4.. i already saw ur guide and its pretty awesome! Nice build!

Im thinking on focus with this affixes: Hp, Hp increase%, Hp steal, Luck, Crit chance, Crit dmg.

For now my build is with talents with the tome and i go easyly trough map (only care about evade ramdom meteors and ranged atackers)
Can u guide me how to make a set of items like yours?

## Post #18 by system (2013-12-31)

I also use build with amulet recall +legion on hat, and using off hand a skull.. its pretty easy to go through, that way was i lvl up to 150floor+ xD then there was when i start to mix talents (mana shield build+blood magic +recall also does a nice job)

## Post #19 by system (2014-01-01)

Lol... I have quite a similar build.

urlaub fürs gehirn

## Post #20 by system (2014-01-06)

To make items like mine, you have to spend hours re-rolling. What I typically do is get around 10 to 30M gold, then max my luck on equips and monster power level 8, then I disenchant the lowest level item with the desired talent on it, and then I enchant/disenchant till the first affix is epic. After that, I go to the main menu, upload my save, then return to enchanting until the second affix is epic, if the first affix disappears, then I download my save file and go back and continue enchanting. Repeat until you get all 6 epic affixes you want. It will take about 1 to 10 hours for each item though. Another method to get a head start is to farm for items with the first few affixes that you want, and make sure they are epic. This method is generally easier.

## Post #21 by system (2014-01-06)

Yeah I've spent a good solid day and a half making my wand the way I wand it Lol.

## Post #22 by system (2014-01-06)

Yeah I made a ring, axe, chest, and helm with all the perfect epic affixes. It was a major pain but worth it in the end.

## Post #23 by system (2014-01-06)

I have amulet. Wep.  Chest. And offhand all epic. Working on the rest. I Jist wish there was a blood mage helm with legion... running empower. Focus. Bloodmage. With max crit chance and dmg. Almost max att spd.  Wand. Skull with recall. And ring +4 all.  19k hp. 3.03m dps

## Post #24 by system (2014-01-06)

Yeah my neck is bloodmagic with 12.5 ice dmg for the extra affix. I think bloodmagic is a necessity for every build.

## Post #25 by system (2014-01-07)

Yeah I'm farming for that neck so I can do the same.

## Post #26 by system (2014-01-07)

Not necessary if you are decimating ignis repeatedly on floor 200 (which by the way is the best way to farm gold if you hire a henchman with max luck; the luck with henchman + legendary status of the boss + twister at high DPS = boss death before he can strike and items with multiple epic affixes which raise the value significantly for items, an epic item with 6 epic affixes at lv 100 = 30k gold a pop, but more commonly with this method you obtain 2 to 4 epic affixes or legendaries which are worth generally 10 - 20k gold respectively.

My wizard has MAYBE 2500 HP w/o blood magic due to empower. He never gets hit.

Another farming method; high DPS and magnify 20+ with teleport, I will post a video

## Post #27 by system (2014-01-07)

Oooh sounds nice. I have been seeing your post on orbs and gauntlets. Been toying and making a set

## Post #28 by system (2014-01-07)

I would be interested in a video showing your affixes and build. Just to see what I can take from it. If that's not out of the question

## Post #29 by system (2014-01-07)

Video will be posted shortly, overhauling my magnify ring to get +50% luck, 15% crit/atkspd, 20%element damage.

Note: With the setup involving teleport as main damage source, I use steiger's fortune to increase drop rate. Drop rate is increased both on my main character and my henchman wizard using this method, to achieve a sum of +100% drop rate, and luck on both characters is maxed at +300% on equip, 100% challenge bonus, and only 50% monster power bonus, to get OHKO's on all enemies. This makes the farming a lot faster in general. In the video I will also have +100% luck boost on both characters from purchase, and +175% on henchman from the monster power level 8 trick to modify his luck, etc. to get +675% on henchman, +550% on main.

With a shrine I could have had higher MF, 725% and 600% respecitively.
https://www.youtube.com/watch?v=dwGyOmsjjkQ&feature=youtu.be

In the video I found and sold 2 legends. Some dungeon runs came up with 4 legends per run with this set up, as you can see, the video is choppy, but you get the idea of how it works. Decimating enemies is easy with this method, it was done on floor 110, at monster power level 3. Plague is more powerful than focus for increasing DPS.

## Post #30 by system (2014-01-07)

Wow.

## Post #31 by system (2014-01-07)

Haha I don't know how to process that at the moment. Heh. I see how that is highly effective for a lvl clearing/farming build. The only thing that concerns me is survivability on higher enemy power. Does the orb deal enough dmg  to have similar outcome? (I def have to make a equip set with more luck)

## Post #32 by system (2014-01-07)

Time to make an orb. You have converted me!

## Post #33 by system (2014-01-07)

Survivability is a problem on floors with meteors falling (i.e. ice or fire areas) but not in act 1 or 2. If you get hit, it could be a problem, but generally speaking, the only issue you'd run into would be when you fight mobs that resist poison, but even then, just blast them with orb and you're good to go. I just got lazy and forgot that I could orb them lol. (sword skill, not off-hand weapon lol, but if you want to really have an easy time, but sacrifice drop rate 50%, then go with the gauntlet and use twister, lower DPS total, but higher damage in practical use)

## Post #34 by system (2014-01-07)

I am starting my orb. If I sub out crit chance (drop to 7pts below cap) and replace with epic mp then I'll have ~50% on 4 items and 24k pooled hp. Now here's to the hours of downloading and rerolling..

## Post #35 by system (2014-01-07)

Beer is good lol. Cheers.

## Post #36 by system (2014-02-15)

Quick video of my warrior on ep8 ignis floor 200, with only 170k dps on stat page

[youtu.be/byYEBblm1PY](http://youtu.be/byYEBblm1PY)

## Post #37 by system (2014-02-15)

Oh god! Amazing

## Post #38 by system (2014-02-16)

That was with unfinished gear set over half my gear is just random rares with epic luck affix

## Post #39 by system (2014-02-16)

Nice, waiting for the final build then

My warrior has only 2 builds : one with 45-50% luck on each pieces and another one based on maxxed Block + resis' (about 700 each) + 40k HP, and that's just a random build, not trying to craft pieces for it. (Unkillable but low DPS, just to tank bosses and packs for my wizard)

I'm trying to get a powerfull wizard, but it seems that warrior can have bigger dps!

## Post #40 by system (2014-02-16)

Not really sure about wizard I just know that warrior has potential for god like dmg

## Post #41 by system (2014-02-16)

I haven't messed around with wizards much. Just got my warrior to 99 I'm at 5.7m. DPS is off though theres builds that are way faster at killing.

## Post #42 by system (2014-02-16)

Yeah kill speed is better than high dmg. Re rolled and grabbed a new helm my dmg is between 12m-20m a second now. We need a time attack floor and clear speed leaderboard.

## Post #43 by system (2014-02-17)

Yeah lol. I've been equipping a piece from the spell sword set and spamming my whirlwind when I don't have any MP. Meteor comes up and I can drop Ignis on level 8 like nothing. But my DPS is at 500k? Makes a lot of sense lol.

## Post #44 by system (2014-02-17)

With an axe I did some testing. Cleave has a higher dmg output ratio than whirlwind, when fighting a single enemy

## Post #45 by system (2014-02-17)

m@ssey : What are the best affixes on a weapon? I saw you explaining somewhere something about the +damage %damage and +elementaldmg ?
On a wizard what are the more worth?

- extra bolt chance
- +damage
- critchance
- critdmg
- %elementaldmg
- +elementaldmg
- %damage
- attkspeed
- glasscanon (can't be found on epic weap)

8 affixes but 6 slots :p

## Post #46 by system (2014-02-17)

+ element DMG is useless, but +% is amazing for DMG output. Torrent/twister proc on dreamwalker ring is best. The procs can yield high damage. +DMG on main hand is the most effective single affix, but +crit DMG/chance at cap + at SPD are vital, I advise reaching these caps on other items than the main hand so you can use +DMG/%dmg/extra bolt chance/+% element DMG on main hand.

## Post #47 by system (2014-02-17)

Try doing 4 or 5 DMG affixes per item and then +5000 HP on each item. That way you never die and you kill quickly.

## Post #48 by system (2014-02-17)

attk speed / crit dmg / crit chance are already capped
Just would know for the weapon if +elementdmg was worth but seems no :p

Btw, what's best between focus and plague?

## Post #49 by system (2014-02-17)

Plague for higher DPS, focus though if you want to do elements other than poison, it almost evens out though either way.

## Post #50 by system (2014-02-18)

Okay thanks!

And have you ever think about doing a "full reduced CD" build to spamm meteor ? (if 100% maybe we can spamm meteor and make a ton of damage?)

Edit : And in your opinion what's the best affixe for a head? wizardry or amplify?

## Post #51 by system (2014-02-18)

If your looking for spell spam go with twister or storm

## Post #52 by system (2014-02-18)

Wizardry for toxic, add that to proc rate of dreamwalker ring and you have a TON of on-hit chances (toxic cloud + 12.5% procs of twister/torrent), amplify if you decide to go prismatic though. Honestly, if you want, you could go with legion/recall + volitile if you have low HP. If you have high damage output and kill quickly, then you'd be able to see this combo snowball quickly.

ON A SIDE NOTE:

Meteor is extremely useful... with magnify. Combine magnify, High DPS, offhand orb teleport, and comet from your staff, (comet alone is massively damaging with magnify) and you will kill everything before it can spawn.

## Post #53 by system (2014-02-18)

Glad a picked warrior so much simpler

## Post #54 by system (2014-02-18)

Its preference, I may invest time in actually playing warrior but the wizard can easily outclass the warrior in gold gathering/xp/heropoints/legend farming by far. Steigers fortune + fortuana + cranocopia = 150% drop rate x 2 (wizard+wizard) + 50% for co-op. I usually go with just + 100% so I can just teleport and kill thinks with the teleport explosion in 1 hit on low difficulty. Playing lv 8 is worthless when you can kill so quickly at lv 4. With max MF its easy to not notice any difference in rewards and still clear floors in under 1 min each.

If I can figure a  way to bind controls with an emulator then I will post videos of high quality so you can actually see me fight.

## Post #55 by system (2014-02-18)

Im trying a wizard with battlemage combo xD i can go easy throug f200ep5 i even killed few times ignis.. Ill post ss on the talent build post

## Post #56 by system (2014-02-19)

The battle mage is great if you can build your affixes correctly around just a single battle mage item. Combining that with Insight will heavily boost your damage.

Edit: Just realized that +50% dodge to dmg/mp/etc. is only for the warrior version, the mage only gets +50% armor per piece of equipment

## Post #57 by system (2014-02-19)

I use:
Legend wand i dont remember name xD later i edit
Epic Mana shield bracer
epic robe with focus
Hat battle mage with insight
Amulet and ring (2/2) living force

It's nice build, later i post ss

Edit: here are the ss, i still testing this build, i enjoy a lot killing this way!
[viewtopic.php?p=3563#p3563](http://shinyboxgames.com/NewSite/phpBB3/viewtopic.php?p=3563#p3563)

## Post #58 by system (2015-01-29)

>
>
>
>
> EDIT: I am now a tester.
> Hey. What is your weapon nature talent? Ex: blessed, strength, wisdom? I need to increase my crit chance and dAmage but I cAnt do it? Hope you help me man
> RECENT CHANGES: (1/6/14)
> Contents:
> 1. Text guides
> a DPS
> b MF
> c re-rolling and cost efficiency
> 2. Video guides
> 3. Future info I want to add
>
> Text guides
>
>
>
> > Multipliers:
> >         Gauntlet = 1.25
> >         Staff = 1.5
> >         Sword = 2
> >         Wand = 1.5
> >
> >         Axe = 2.5
> >         Sword = 1.5
> >         Hammer = 1.5
> >         Lance = 5.5
>
>
>
>
> >
> > Gauntlet
> > Base Damage = 64
> > + Attack Speed = 0
> > Animation Speed = 40
> >
> > Staff
> > Base Damage = 45
> > + Attack Speed = 10
> > Animation Speed = 40
> >
> > Sword
> > Base Damage = 30
> > + Attack Speed = 20
> > Animation Speed = 40
> >
> > Wand
> > Base Damage = 27
> > + Attack Speed = 60
> > Animation Speed = 40
> >
> >
> > Axe
> > Base Damage = 26
> > + Attack Speed = 15
> > Animation Speed = 40
> >
> > Sword
> > Base Damage = 24
> > + Attack Speed = 0
> > Animation Speed = 18
> >
> > Hammer
> > Base Damage = 110
> > + Attack Speed = 0
> > Animation Speed = 82
> >
> > Lance
> > Base Damage = 30
> > + Attack Speed = 20
> > Animation Speed = 110
> >
> > And the damage scaling formula:
>
>
>
>
> Unverified section:
>
>
>
>
> Affixes:
> +%ELEMENT or ARCANE damage:
>
>
> +%ATK SPD: (base # of atks/sec + (2.5* (1+%ATK SPD/100) - 2.5))
>
>
> MF:
>                100% - Challenge completion bonus;
>                 300% - Equipment (if all have luck maxed at 50%)
>                 75%  - Shrine boost
>                 100% - Luck boost purchase
>                 0 to 175% from difficulty
>
> Re-rolling, enchanting, and cost efficiency
>
>
>
>
>
>
>
>
>
> Video guides
>
> 3. 3.0M DPS & oddity of + to bolt chance subtracting DPS:
>           https://www.youtube.com/watch?v=db37nySHODE
>             https://www.youtube.com/watch?v=dwGyOmsjjkQ&feature=youtu.be
>
>
>
>
>
> WARRIOR DPS AFFIXES
>
>
>
>
> Stats Page:
>
>
> DPS displayed is without the shrine, with it is 5.30M
>

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor
import os
import win32com.client
from ebooklib import epub
from datetime import datetime, timezone


# List of all 31 Devotional Entries for January 2027
january_devotionals = [
    {
        "date_title": "January 1 | Stepping Onto the Straight Path",
        "core_text": "“So Jotham became mighty, because he prepared his ways before the LORD his God.”",
        "core_citation": "2 Chronicles 27:6",
        "body": [
            "Happy New Year!",
            "We spent the whole of 2026 on the theme of desiring God, and what a year it was! We have a different focus this year. May God help us make the most of it.",
            "You will find that we will touch on many different things this year, as we did last year. Some of them are likely to be the same, only seen from another perspective. This is not because we have run out of ideas, but because the things of God, as they apply to a believer in Christ Jesus, are not easily mastered. We therefore profit from them through repetition and emphasis.",
            "The same is true of our everyday Christian experience, and this is why many believers quickly get tired. You cannot allow yourself to get tired and remain tired. Rather, prepare yourself so that nothing will shake you from the path of life and of pleasing God.",
            "So let us be like Jotham, king of Judah, this year. He prepared his ways before the Lord his God and became mighty because of it. Tell yourself today that you will walk a straight path before the Lord this year, whether the path is dull or discombobulating.",
            "If you step onto the path with your heart prepared like this, you will walk further in God than you did last year. It is our sincere hope that after 365 days have passed, we will have done the will of God, giving glory to His grace and earning His praise.",
            "Welcome to 2027!"
        ],
        "mv_text": "“Ponder the path of thy feet, and let all thy ways be established.”",
        "mv_citation": "Proverbs 4:26",
        "prayer": "Father, help me prepare my heart and ways before You this year. Give me the grace and determination to remain steadfast on the path of righteousness, regardless of the challenges or distractions I encounter. May my life bring You glory and earn Your praise. Amen."
    },
    {
        "date_title": "January 2 | An Honest Inventory",
        "core_text": "“Let us search and try our ways, and turn again to the LORD.”",
        "core_citation": "Lamentations 3:40",
        "body": [
            "Today is our second step into the New Year. What better way is there to take this step than to take it in God? Our key verse carries the same idea in its call to test and examine our ways so that we can return to the Lord.",
            "When Jeremiah penned these words, his immediate audience were people who knew that Jerusalem was in ruins. They wanted something better than their current circumstances. The prophet hoped they would realise that things needed to change, and that they themselves needed to change. When these changes are made towards God, they can yield beautiful results.",
            "We are saying the same to you today: test and examine your ways.",
            "To test your ways is to hold your habits next to what God has said. That is why King David asks the Lord for help. “Search me,” he says, asking God to point out any “grievous way” in him, a way he might have taken that was unknowingly causing him harm (Psalm 139:23–24).",
            "Why did Jeremiah ask that we examine our ways? Because they can lead us to outcomes that are consistently against the will of God. And why does David ask God to help him search his heart? Because we are poor judges of our own faults.",
            "Let us therefore go before the Lord today and apply the same wisdom. Let us ask the good Lord to help us examine our ways, so that we can walk with Him on the path that is everlasting."
        ],
        "mv_text": "“Search me, O God, and know my heart: try me, and know my thoughts: And see if there be any wicked way in me, and lead me in the way everlasting.”",
        "mv_citation": "Psalm 139:23–24",
        "prayer": "Father, open my eyes to habits, attitudes and actions that are contrary to Your will. Give me the humility to acknowledge my faults and the grace to make the necessary changes, so that I may walk with You in the way everlasting. Amen."
    },
    {
        "date_title": "January 3 | Weightless",
        "core_text": "“Wherefore seeing we also are compassed about with so great a cloud of witnesses, let us lay aside every weight, and the sin which doth so easily beset us, and let us run with patience the race that is set before us.”",
        "core_citation": "Hebrews 12:1",
        "body": [
            "We’re likely to dwell on a lot of path-related ideas this month, so it is not too early to dish out something clever. Here goes: you think you’re carrying the weight, until it wears you out. Yes, it is dry and not so cleverly put, but it is so true that Scripture agrees wholeheartedly with it.",
            "In Hebrews 12:1, we are handed two things that we must put down if we want to walk well with God. “Every weight” is number one, and “the sin which doth so easily beset us” is number two. While the writer does not tell us exactly what these weights or sins are, he doesn’t forget to mention that we must throw them off.",
            "Knowing what we do about the will of God, it is not difficult to guess what these things are: whatever slows you down as you walk with God, and whatever God does not approve of, which is sin. If you are unable to run well with a thing, even if other people seem to be managing well with it, it is a weight to you. Every weight is personal, so it falls to you to identify yours and, with prayer, discipline and the help of God, to put them aside.",
            "Once more, the journey to eternal life continues in this New Year. So check what load you are carrying before you set out fully, and carry only what is needed for the road. May God grant us all the wisdom to cast all else aside."
        ],
        "mv_text": "“Looking unto Jesus the author and finisher of our faith; who for the joy that was set before him endured the cross, despising the shame, and is set down at the right hand of the throne of God.”",
        "mv_citation": "Hebrews 12:2",
        "prayer": "Father, give me the strength to let go of anything that slows my spiritual progress, and help me run this race with endurance, keeping my eyes fixed on Jesus. Amen."
    },
    {
        "date_title": "January 4 | Guard Your Heart and Your Mouth",
        "core_text": "“Guard your heart above all else, for it determines the course of your life. Avoid all perverse talk; stay away from corrupt speech.”",
        "core_citation": "Proverbs 4:23–24",
        "body": [
            "The instructions in the concluding verses of Proverbs chapter 4 emphasise carefulness and a lot of discernment. Today, we see the heart not as an organ responsible for pumping blood but as the best biblical word to sum up the inner life of each person. It includes the mind, will, and emotions, which are responsible for a person’s feeling and choosing. As a writer puts it, “What the heart most loves and trusts, the mind finds reasonable, the emotions find desirable, and the will finds doable.” Therefore, to guard the heart is to guide one’s course of life.",
            "The mouth, on the other hand, reveals the true condition of one’s heart, as we see in Psalm 5:9, where corrupt hearts and deceitful tongues go together. The Bible also speaks of the perverted heart, the crooked heart, the backslider in heart, the deceitful heart, the foolish heart, and so on.",
            "A person can choose to lie to themself and everyone around, using deceitful speech to cover up the real inner nature. But not you reading the devotional this day.",
            "It is important to submit your heart to the One who knows and will judge it, for the Lord tests and weighs the heart (Proverbs 17:3, 21:2). It takes the daily renewing of the mind in the Word of God, worship of God, and total trust in God. While at it, keep your mouth so as not to defile the process, until what proceeds from you is worship from a clean heart."
        ],
        "mv_text": "“Create in me a clean heart, O God. Renew a loyal spirit within me.”",
        "mv_citation": "Psalm 51:10",
        "prayer": "Create in me a clean heart and purify me so that I may worship you. Amen."
    },
    {
        "date_title": "January 5 | Keep Your Eyes Straight Ahead",
        "core_text": "“Peter turned around and saw behind them the disciple Jesus loved—the one who had leaned over to Jesus during supper and asked, ‘Lord, who will betray you?’ Peter asked Jesus, ‘What about him, Lord?’ Jesus replied, ‘If I want him to remain alive until I return, what is that to you? As for you, follow me.’”",
        "core_citation": "John 21:20–22",
        "body": [
            "The responses and conversations the Lord had with His disciples and has with us are so loaded that they have to be unpacked. But in unpacking them, it is important that we do not lose sight of the point He makes for the season we are in. In today’s leading Bible reference, for example, Peter should have focused on the “as for you, follow me.”",
            "The world we live in is full of distractions and sinful side attractions in the form of hustle and relaxation. Even new knowledge can derail us from the way. But the path has been paved already, and many have trodden it successfully. The destination is confirmed, which is a place in eternity with Jesus. And we know of a crowd in heaven. So many made it. You can make it too.",
            "Now is not the time to ask funny questions like, “Is bribery really a sin?” and make statements like, “Fornication was not mentioned in the Bible, only adultery.” Do not joke with sin.",
            "It is apt that the Bible compares you to an athlete, asking you to run the race set before you (Hebrews 12:1), and to do it competitively, not as one boxing the air (1 Corinthians 9:26). But what exactly are you competing against? You are competing against yourself, the version of yourself that wants to send you to hell—the flesh.",
            "It is a new year and new goals have been set. Do well to reach the finish line. Most importantly, stay on course in and to the kingdom of God."
        ],
        "mv_text": "“Look straight ahead, and fix your eyes on what lies before you.”",
        "mv_citation": "Proverbs 4:25",
        "prayer": "Lord, you are my prize, my reward. Help me fix my eyes on you until I am with you forever. Amen."
    },
    {
        "date_title": "January 6 | Leave Yesterday Behind",
        "core_text": "“No, dear brothers and sisters, I have not achieved it, but I focus on this one thing: Forgetting the past and looking forward to what lies ahead, I press on to reach the end of the race and receive the heavenly prize for which God, through Christ Jesus, is calling us.”",
        "core_citation": "Philippians 3:13–14",
        "body": [
            "If you are to describe the Christian race, would it be a long-distance or a short sprint race? Whichever you think it is, have the following in mind for the purpose of today’s devotional.",
            "First, you are presently on track. No matter the spiritual height you believe you have attained and how much you can exercise faith, there is still progress to be made, as even Paul admitted he had not yet arrived (Philippians 3:12).",
            "Secondly, run for a prize. Do it as though there is just one prize to be won, just one reward: Jesus, the author and perfecter of our faith. Do you recognize Jesus as a reward, the way the psalmist saw the Lord as his portion and inheritance (Psalm 16:5–6)? Selah.",
            "Lastly, leave yesterday behind. An athlete gets rid of every weight that can hold him back, and you need to be light enough too. Therefore, repent of besetting sin. Jesus did not go through shame on the cross for you to be battered by the shameful aftermath of besetting sin.",
            "There is grace for you in Christ Jesus, for where sin abounds, grace abounds much more (Romans 5:20). Forgive past mistakes. You did not know better then, but you know better now, so you can make better choices.",
            "It is foolish to hold on to the wrong way because of how far you have gone in it and how much you have sacrificed. Do not be deceived. You cannot out-sacrifice the eternal sacrifice of Jesus. Grace to you."
        ],
        "mv_text": "“But forget all that—it is nothing compared to what I am going to do. For I am about to do something new. See, I have already begun! Do you not see it? I will make a pathway through the wilderness. I will create rivers in the dry wasteland.”",
        "mv_citation": "Isaiah 43:18–19",
        "prayer": "Dear Father, help me do away with every false idea I have of myself and uphold my new identity in You. Amen."
    },
    {
        "date_title": "January 7 | Prepare Your Ways Before the Lord",
        "core_text": "“So Jotham became mighty because he prepared his way before the Lord his God.”",
        "core_citation": "2 Chronicles 27:6",
        "body": [
            "From the first to the last books of the Bible, it is made clear to the reader that the Lord is omniscient. It makes sense, then, to look to Him for direction, as Bible characters like Jotham did.",
            "A shared trait among humans is the ability to dream. It is present in both the hardworking and the lazy, rich and poor, and even the old and young. Everyone has desires and expectations. But the Lord has His plan and purpose for our lives, both general and specific.",
            "On a general note, He wills that you will be saved and spend eternity with Him, and that we spread the good news of Christ. On a specific scale, He has things He wants you to do, time after time and season after season.",
            "Therefore, we are right to assume that in order to keep to the path and plans of God for your life, salvation inclusive, we need to be directed by Him. In prayers and in the word of God, we can hear His voice. His word presents to us a blueprint on how to do life that will result in us doing the right things, and in moments when the right thing is hard to deduce, we pray to Him.",
            "Preparing your way before God is allowing Him the room to direct you. We should draw encouragement from Jotham and the book of Proverbs. Jotham prepared his way before God and became mighty, and we can have our plans, but the Lord will direct us if we let Him (Proverbs 3:6)."
        ],
        "mv_text": "“A man’s heart plans his way, but the Lord directs his steps.”",
        "mv_citation": "Proverbs 16:9",
        "prayer": "My Lord and Father, teach me to be patient enough to wait on You. Deliver me and help me pay no mind to the pressures and worries that would lead me towards hasty roads. Amen."
    },
    {
        "date_title": "January 8 | Hold Your Strength Humbly Before God",
        "core_text": "“In Jerusalem he made engines of war invented by skillful men to be on the towers and on the corners for the purpose of shooting arrows and great stones. Hence his fame spread afar, for he was marvelously helped until he was strong. But when he became strong, his heart was so proud that he acted corruptly, and he was unfaithful to the Lord his God, for he entered the temple of the Lord to burn incense on the altar of incense.”",
        "core_citation": "2 Chronicles 26:15–16, NASB1995",
        "body": [
            "In biblical context, strength is understood to be the ability to perform tasks, overcome obstacles, and endure hardships. We are also shown that God is not opposed to strong people. Instead, He helps them become strong, and Scripture emphasises that this is something He is very willing to do (Isaiah 40:29).",
            "However, no height you have been strengthened to climb is high enough to cause you to decide which instructions of God are for you and which are not well suited. That was a foolish mistake on Uzziah’s part, and the Bible was careful enough to note that his son, Jotham, was no partaker in the foolishness of his father. You are to either humble yourself before God or face the possibility of being humbled by Him.",
            "The lesson today is this: a way we hold our strength humbly before the Lord is by honouring His instructions to us."
        ],
        "mv_text": "“So Jotham became mighty because he ordered his ways before the Lord his God.”",
        "mv_citation": "2 Chronicles 27:6",
        "prayer": "Lord, rid me of every foolish pride that has caused my heart to be lifted up against you. Help me remember always that my help is from you and you alone. Amen."
    },
    {
        "date_title": "January 9 | Settle Your Resolve Early",
        "core_text": "“If it is disagreeable in your sight to serve the Lord, choose for yourselves today whom you will serve: whether the gods which your fathers served which were beyond the River, or the gods of the Amorites in whose land you are living; but as for me and my house, we will serve the Lord.”",
        "core_citation": "Joshua 24:15",
        "body": [
            "Settling your resolve early simply involves making up your mind to do something. A person with this kind of attitude in our faith may be well aware that not every season of life will be smooth sailing but is steeled into that path of commitment regardless. It is a great form of preparedness and a way to ensure continuance in our Christian walk.",
            "We see the example in Joshua when he was sent to spy on the promised land. His disposition was already that regardless of the giants and inhabitants they could now see, the Lord had promised them that land. So, he made up his mind to believe God and was ready to follow Him all the way through.",
            "Though this story is about following through to get to the promise of God, it is still very richly applicable for us who are striving towards that perfect day.",
            "It is a matter of necessity that we make the decision to follow Christ until the very end, or as Jesus puts it, count the cost. The Lord Jesus never hid the fact that following may not be the easiest thing you will ever do, but He still beckons. A man who will make the decision to follow even while aware of what it consists of is the man who is most likely to finish strong."
        ],
        "mv_text": "“I will keep my solemn promise to obey your just instructions.”",
        "mv_citation": "Psalm 119:106",
        "prayer": "Lord, grant me the courage to keep to the decision to follow you and to do righteousness. Amen."
    },
    {
        "date_title": "January 10 | Seek Direction Before You Act",
        "core_text": "“Trust in the Lord with all your heart, And lean not on your own understanding; In all your ways acknowledge Him, And He shall direct your paths.”",
        "core_citation": "Proverbs 3:5–6",
        "body": [
            "It would be a great thing if everyone desired truth to be their guide to living life. For those who do, however, there is provision made available. There is just one way that is true and it is God’s way. It therefore follows that unless you want to be caught up in living a lie, you need to learn to turn your heart towards searching for God’s truth.",
            "Seeking here implies you have to look for it. What this looks like for us is enquiring of God in prayers and in His word about what the truth is. The path of life is the path of the Lord and we absolutely cannot afford to assume it. When we assume, it opens us up to the lies of the enemy as well as the insistent temptations of the flesh.",
            "An assuming individual will never be able to distinguish between truth and lies and would only live life by guesses. Don’t forget that the devil is going around seeking ways to pull us off the Lord’s path.",
            "If you would make straight paths for your feet, you would need to know exactly what they are and how to keep to them. You can only do this by seeking from the Lord what the right direction is."
        ],
        "mv_text": "“Show me Your ways, O Lord; Teach me Your paths. Lead me in Your truth and teach me, For You are the God of my salvation; On You I wait all the day.”",
        "mv_citation": "Psalm 25:4–5",
        "prayer": "My Saviour, in You is everlasting truth and pure love for me. You will never lead me astray, help me remain in You. Grant me the strength to seek You, all the days of my life and even until my last breath. Amen."
    },
    {
        "date_title": "January 11 | Fix Your Daily Appointment with God",
        "core_text": "“And in the morning, rising up a great while before day, he went out, and departed into a solitary place, and there prayed.”",
        "core_citation": "Mark 1:35",
        "body": [
            "There’s a popular song we used to sing while growing up that went, “Read your Bible, pray every day, if you want to grow.” It has not stopped being true that the Lord is more easily found in simple things than in complicated ones, in the usual, constant patterns than in groundbreaking scenarios, and in the still small voice than in thundering shouts.",
            "Hence the need to give ourselves to seeking Him daily. Each day, as we get to behold the sun, let us commit ourselves to reading our Bibles and praying. This simple practice will make us more stable Christians, grounded and abounding in every good work, and able to resist the temptations of the devil.",
            "This will not come easy. We tend to get busier each day, but let this comfort you: you don’t get less busy (no consistent person does), you just get more organized. Praying and studying the Bible every day, dear brethren, is the secret to a successful Christian race."
        ],
        "mv_text": "“The Lord is nigh unto all them that call upon Him, to all that call upon Him in truth.”",
        "mv_citation": "Psalm 145:18",
        "prayer": "Lord, help me to be more committed to the daily practice of praying and studying the Bible."
    },
    {
        "date_title": "January 12 | Stay Close to God’s People",
        "core_text": "“One thing have I desired of the Lord, that will I seek after; That I may dwell in the house of the Lord all the days of my life, To behold the beauty of the Lord, and to enquire in his temple.”",
        "core_citation": "Psalm 27:4",
        "body": [
            "In our journey of faith as Christians, there may come a time when we begin to feel that our local assembly no longer operates at our level in knowledge, revelation, spiritual understanding, or other advantages we may have received through the Spirit. When you find yourself in such a position, be careful; you may be standing dangerously close to one of Satan’s traps.",
            "The gathering of believers is ordained by God for our preservation, growth, and spiritual safety. Within the fellowship of the brethren, we have the privilege of being accountable to one another.",
            "We are also assured of encouragement and support when we stumble or fall. As Scripture reminds us, “For if they fall, the one will lift up his fellow: but woe to him that is alone when he falleth; for he hath not another to help him up” (Ecclesiastes 4:10).",
            "One of the enemy’s subtle strategies is to make a believer feel so spiritually advanced that he begins to consider fellowship unnecessary. He seeks to isolate us from the very people God has ordained to strengthen, correct, encourage, and preserve us. Never yield to this temptation.",
            "Do not allow a sense of spiritual superiority to separate you from the body of Christ. Remain humble, submit to godly leadership, and be willing to receive counsel, for Scripture says, “In the multitude of counsellors there is safety” (Proverbs 11:14).",
            "Remember, spiritual growth should produce greater humility, and deeper revelation should produce greater love. God has His people. Stay connected to them, and do not abandon the safety of godly fellowship because you feel you have outgrown it."
        ],
        "mv_text": "“And let us consider [thoughtfully] how we may encourage one another to love and to do good deeds, not forsaking our meeting together [as believers for worship and instruction], as is the habit of some, but encouraging one another; and all the more [faithfully] as you see the day [of Christ’s return] approaching.”",
        "mv_citation": "Hebrews 10:24–25, AMP",
        "prayer": "Lord, help me to faithfully remain where You have planted me to grow."
    },
    {
        "date_title": "January 13 | Everything Under God’s Direction",
        "core_text": "“Commit your works to the Lord, And your thoughts will be established.”",
        "core_citation": "Proverbs 16:3",
        "body": [
            "The Bible has a reputation for using a lot of symbolism. Two reasons for this are: one, the original language of Hebrew, especially, is highly visual; and two, symbols pack dense meaning into short phrases, so messages are memorable and emotionally resonant. But if you think that makes the Christian life one of symbolic compliance, obscure obligations, and doing whatever feels right to you or whatever you can defend, think again.",
            "For example, the Bible is very big on committing our ways to the Lord. Proverbs 16:3 even declares that this is the prerequisite for your plans to be established. This shows that God pays close enough attention to our daily life to know what we have committed to Him and what we have not.",
            "How much of what you have set aside to do today serves the interests of God? What about tomorrow, and your plans for the rest of the year? What about your time, work, and money?",
            "What we hope you understand today is that there are only 24 hours in a day. Make a conscious effort to make the best use of this time, first understanding what the will of the Lord is (Ephesians 5:17), then actually handing your time over to Him. It’s what we have been saying before: be deliberate about God having the first say and the most say. Let everything glorify Him and only Him.",
            "Two things we are sure of: bringing your work and calendar under God gets easier the more you do it, and God is always sending grace, strength, wisdom and so much more. May we all realize the will of God for our lives as we put these simple, but not so easy, habits to work."
        ],
        "mv_text": "“Commit your works to the Lord, And your thoughts will be established.”",
        "mv_citation": "Proverbs 16:3",
        "prayer": "Father, help me surrender my time, work, plans, and resources to Your direction. Teach me to prioritise Your will in all I do and use each day in ways that bring glory to Your name. Amen."
    },
    {
        "date_title": "January 14 | Draw Strength From God",
        "core_text": "“So Jotham became mighty, because he prepared his ways before the LORD his God.”",
        "core_citation": "2 Chronicles 27:6, NKJV",
        "body": [
            "We are two weeks into the year, and some of us may already be feeling the weight of the plans we made on the first day. The excitement of a new beginning can disappear quickly when work, family and unexpected problems all demand our attention. Where, then, do we find the strength to continue?",
            "Jotham’s life gives us an answer. He was a king with a position and an army, yet Scripture traces his might to the way he prepared his ways before God. His life was first settled before the Lord, and his strength grew from there.",
            "We find true strength in the secret place with God. If you try to walk a straight path on your own, the pressures of Babylon will wear you out. You may grow tired and bitter, and eventually give in.",
            "Jesus shows us the way. He often withdrew to pray (Luke 5:16). When He rose from the table to wash His disciples’ feet, He did so knowing that He had come from God (John 13:3–4). Like our Lord, a person who draws strength from God can serve others humbly without breaking down.",
            "So before you face the demands of today, take time to be with God. Tell Him where you are weak, and listen to Him through His Word. You may not feel mighty at once, but keep returning to Him daily. He will give you strength to stand, to serve and to stay clean."
        ],
        "mv_text": "“He gives power to the weak, And to those who have no might He increases strength.”",
        "mv_citation": "Isaiah 40:29",
        "prayer": "Lord, I am weak on my own. Strengthen me in Your presence, so my feet can stay straight. Amen."
    },
    {
        "date_title": "January 15 | Serving in Babylon Without Becoming Babylonian",
        "core_text": "“Then the king instructed Ashpenaz, the master of his eunuchs, to bring some of the children of Israel and some of the king’s descendants and some of the nobles, young men in whom there was no blemish, but good-looking, gifted in all wisdom, possessing knowledge and quick to understand, who had ability to serve in the king’s palace, and whom they might teach the language and literature of the Chaldeans.”",
        "core_citation": "Daniel 1:3–4, NKJV",
        "body": [
            "Many of us spend much of the week in places where our faith is not shared, like offices, classrooms and markets. In some of them, dishonesty is treated as normal and holding to your convictions can make you look strange. How should a believer live there? Jesus prayed that His followers would be kept from evil while they remained in the world (John 17:15), and Daniel shows us what this can look like.",
            "Along with a job, Babylon gave Daniel a new education, a new diet and a new name, all of which could change his thinking, his appetite and his identity. The world still works this way. It does not always attack you openly. It can train you and feed you until you forget who you are.",
            "Daniel served the king without surrendering to the system. He learned their language and worked in their palace, yet he kept his faith. You too can learn the skills your work requires and keep your convictions. You can be promoted in a corrupt system and remain clean.",
            "As you go out today, give your best to your work. Be punctual, be diligent and be honest. When you are asked to do what will defile you, refuse respectfully, as Daniel did. Remember whose you are, wherever you have been placed."
        ],
        "mv_text": "“But Daniel purposed in his heart that he would not defile himself with the portion of the king’s delicacies, nor with the wine which he drank; therefore he requested of the chief of the eunuchs that he might not defile himself.”",
        "mv_citation": "Daniel 1:8, NKJV",
        "prayer": "Lord, give me wisdom. Help me to serve excellently where You have placed me, but never let Babylon enter my heart. Amen."
    },
    {
        "date_title": "January 16 | Learn to Recognise Defilement",
        "core_text": "“But Daniel purposed in his heart that he would not defile himself with the portion of the king’s delicacies, nor with the wine which he drank.”",
        "core_citation": "Daniel 1:8, NKJV",
        "body": [
            "Yesterday, we saw that it is possible to serve in Babylon and remain clean. To do so, however, we must be able to tell when something threatens to stain us. A person cannot avoid a danger he does not recognise.",
            "Daniel did not wait until the food was placed before him to think about it. He already knew what would defile him. Many people fall because they never learned to recognise temptation, and what looks like a blessing can be a trap if it takes you away from God.",
            "Defilement is not always an open sin. Sometimes it is a small compromise that slowly stains your conscience, such as laughing at an unclean joke, cutting corners, bending the truth or feeding a wrong appetite. If you do not call it what it is, you will soon begin to call it normal.",
            "Thankfully, God has not left you to guess. His Word shows you what defiles, and His Spirit warns you when you are drawing close to it. Pay attention to that warning, even when the matter seems small or others see nothing wrong with it.",
            "Take a moment today to think about what you have been allowing. Is there anything that once troubled your conscience but no longer does? Bring it before God honestly. If you have already been stained, confess it, for He is faithful to forgive and cleanse us (1 John 1:9). Then ask Him to help you walk away from it."
        ],
        "mv_text": "“Therefore, having these promises, beloved, let us cleanse ourselves from all filthiness of the flesh and spirit, perfecting holiness in the fear of God.”",
        "mv_citation": "2 Corinthians 7:1, NKJV",
        "prayer": "Lord, open my eyes to see defilement for what it truly is. Give me courage to refuse it before it touches my heart. Amen."
    },
    {
        "date_title": "January 17 | Decide Before the Test Arrives",
        "core_text": "“But Daniel purposed in his heart that he would not defile himself with the portion of the king’s delicacies, nor with the wine which he drank.”",
        "core_citation": "Daniel 1:8, NKJV",
        "body": [
            "Students prepare before an examination, and farmers prepare the ground before the rains. We understand the value of getting ready in many areas of life, yet we often face temptation with no preparation at all. Having learned to recognize defilement, we must now decide what we will do about it.",
            "Daniel’s victory began before he ever got to the king’s table, because he had already made up his mind. He did not wait for pressure, promotion or people’s opinions before deciding where he stood.",
            "Many people fall because they try to decide in the moment of temptation, when their feelings are strong and their convictions are weak. That is why you must decide now. Decide what you will not watch, what you will not eat and what you will not say, and settle that nothing will be worth trading your purity for.",
            "It helps to be specific. If you know that certain places, conversations or habits easily draw you into sin, choose ahead of time how you will respond to them. Hide God’s Word in your heart, ask for His help and, where necessary, tell a trusted believer who can hold you accountable.",
            "You may not know when the test will come or what form it will take. You can, however, settle today whom you will obey. When your heart is prepared beforehand, you can face that moment with your answer ready."
        ],
        "mv_text": "“Your word I have hidden in my heart, that I might not sin against You.”",
        "mv_citation": "Psalm 119:11, NKJV",
        "prayer": "Father, establish my heart in Your truth before temptation comes. Give me the discipline to make godly decisions in advance and the strength to remain faithful when my convictions are tested. Amen."
    },
    {
        "date_title": "January 18 | Guard What Feeds Your Mind",
        "core_text": "“I will set no worthless thing before my eyes; I hate the work of those who fall away; It shall not cling to me.”",
        "core_citation": "Psalm 101:3",
        "body": [
            "The mind plays an important role in shaping our thoughts, beliefs, attitudes, and actions. What we continually expose our minds to can influence our behaviour, our thoughts, and our desires. This is why guarding our minds is necessary if we intend to live a godly life.",
            "In Psalm 101:3, David declares that he will set no worthless thing before his eyes. This shows the importance of being deliberate about what we allow into our minds. Although we cannot always control every thought that enters them, we can decide which thoughts to entertain or discard. The Lord Jesus implied in John 14:1 that we have a say over our troubled hearts, and we exercise it by changing what we focus our minds on. In Colossians 3:2 and Philippians 4:8, the Apostle Paul tells us where and what to set our minds on: on things above, and on things that are true, honest, just, pure, lovely, of good report, virtuous, and praiseworthy.",
            "To cultivate such thinking, we must fill our minds with materials that promote godliness. These include the Word of God, sound Christian books and teachings, godly conversations, and songs that glorify God. We must also judge whatever we are exposed to by the standards of Scripture."
        ],
        "mv_text": "“Set your minds on the things that are above, not on the things that are on earth.”",
        "mv_citation": "Colossians 3:2",
        "prayer": "Father, I ask in the name of Jesus Christ that You help me to keep Your laws in my heart, so that I will be able to do Your will. Amen."
    },
    {
        "date_title": "January 19 | Turn Down the Tempting Perk",
        "core_text": "“And be not conformed to this world: but be ye transformed by the renewing of your mind, that ye may prove what is that good, and acceptable, and perfect, will of God.”",
        "core_citation": "Romans 12:2",
        "body": [
            "Our life experiences and the things we are exposed to gradually mould our value system, and we subconsciously make decisions based on what we consider important. Since our lives are shaped by the choices we make, it is important that we develop the right values if we desire to please the Lord.",
            "As we live in this world, we will constantly be presented with choices. King Nebuchadnezzar made provision for the young men brought into his palace, providing for their well-being from his own resources. In the same way, the world presents us with various opportunities, privileges, and pleasures simply because we live in it. However, we should not necessarily accept everything it offers.",
            "In Daniel 1:8 and Hebrews 11:24–26, we see Daniel and Moses make choices that went against what we consider natural. Daniel declined the king’s provision, and Moses rejected the privileges of Pharaoh’s household.",
            "From a natural standpoint, the king was simply providing for those under his care, and Moses was entitled to enjoy the privileges of the household he was raised in. Why, then, did both men choose differently? Their decisions were guided by what they valued. They considered their relationship with God more important than the privileges before them.",
            "We must therefore expose ourselves to the Word of God so that we will have the correct value system. As we do, our understanding of what is right, valuable, and pleasing to Him is refined. This, in turn, helps us discern the grey areas in the many things the world presents to us."
        ],
        "mv_text": "“Keep thy heart with all diligence; for out of it are the issues of life.”",
        "mv_citation": "Proverbs 4:23",
        "prayer": "Father, help me to value my relationship with You above the pleasures and privileges of this world. Give me a heart that delights in pleasing You and the courage to turn down anything that would draw me away from Your will. Amen."
    },
    {
        "date_title": "January 20 | Hold Your Conviction with Grace",
        "core_text": "“But Daniel made up his mind that he would not defile himself with the king’s choice food or with the wine which he drank; so he sought permission from the commander of the officials that he might not defile himself.”",
        "core_citation": "Daniel 1:8",
        "body": [
            "God created us to live, grow and learn among people. We interact daily with those who share our views and beliefs and those who don’t. How we relate with people who don’t see the world through the same lens as we do matters. This is why holding our convictions with grace is essential.",
            "In the earthly ministry of the Lord Jesus, we see a clear pattern in how He related with people. Toward sinners and tax collectors, He was compassionate and gentle, yet He never approved of their sins. He ate with them and spoke the truth in love to draw them to repentance. With the Pharisees and religious leaders, who knew the Scriptures but did not act accordingly, He spoke firmly, exposing their hypocrisy without fear.",
            "In Colossians 4:5–6, the Apostle Paul instructs believers to walk in wisdom toward those who are outside, redeeming the time, and to let their speech always be with grace, seasoned with salt, so that they may know how to answer each person.",
            "To live this out, we must be intentional about our speech and conduct. Grace does not mean watering down the truth, nor does it permit us to be harsh toward the lost. The onus is on us to communicate with wisdom so that the way we relate with people reflects Christ."
        ],
        "mv_text": "“Let there be no more foul language, but good words instead—words suitable for the occasion, which God can use to help other people.”",
        "mv_citation": "Ephesians 4:29, JB Phillips",
        "prayer": "Father, help me to remain steadfast in my convictions without losing my Christian virtues. Teach me to communicate with wisdom, speak with kindness, and stand for what is right without becoming arrogant or unkind. Amen."
    },
    {
        "date_title": "January 21 | Leave the Outcome with God",
        "core_text": "“Therefore the Lord God of Israel declares, ‘I did indeed say that your house and the house of your father was to walk before Me forever’; but now the Lord declares, ‘Far be it from Me—for those who honor Me I will honor, and those who despise Me will be insignificant.’”",
        "core_citation": "1 Samuel 2:30",
        "body": [
            "Living with uncertainty is nerve-racking for humans. We often make calculated decisions because we desire to know and influence the outcome of our lives. As a result, we shy away from anything that seems to threaten the picture we have in mind. Unfortunately, this desire for certainty can lead us to compromise what we believe.",
            "When Daniel and his friends decided not to defile themselves with the king’s food, they did so because they wanted to honour God by keeping His command. Daniel asked the official in charge of them to test them for ten days on vegetables, and God honoured them: at the end of that period, they appeared healthier than those who ate the royal food (Daniel 1:8–16).",
            "We also see the Lord’s favour in the official’s agreement to their terms, even though such decisions could put lives at risk. Psalm 5:12 tells us that the Lord blesses the righteous and surrounds them with favour as with a shield. As God’s children, we have His favour working in our lives, and we know that all things are working for our good, even when they seem to work against us.",
            "For this reason, we should remain faithful, honour the Lord, and stop trying to control everything. The Bible tells us that our times are in His hands (Psalm 31:15)."
        ],
        "mv_text": "“Trust in the LORD with all your heart and do not lean on your own understanding. In all your ways acknowledge Him, and He will make your paths straight.”",
        "mv_citation": "Proverbs 3:5–6",
        "prayer": "Father, help me to trust You beyond what I can see or predict. May my obedience never depend on favourable outcomes, but on my love and reverence for You. Amen."
    },
    {
        "date_title": "January 22 | Stand Firm When Others Compromise",
        "core_text": "“You shall not follow a crowd to do evil; nor shall you testify in a dispute so as to turn aside after many to pervert justice.”",
        "core_citation": "Exodus 23:2, NKJV",
        "body": [
            "It is easier to walk with a crowd going into a ditch than to walk alone on the right path. Yet those who ended well in Scripture refused to compromise, whatever their circumstances.",
            "Jotham was king and could have done whatever he wanted. The people around him continued in their corrupt practices, but he did what was right in the sight of the Lord.",
            "Joseph was a slave in a foreign land. Giving in to Potiphar’s wife might have seemed a way to secure his position. Yet in a house where no one else was watching, he said no, because he would not sin against God.",
            "Daniel, a captive in Babylon, chose not to defile himself with the king’s meat. It is hard to refuse something attractive when others are enjoying it, but it is possible.",
            "God honoured these men. Jotham became mighty, Joseph rose to a position next to the king, and Daniel distinguished himself.",
            "When the ways of the world begin to look bright to you, be careful, for you may be starting to compromise. Jesus is the true light. God holds each of us responsible for our own choices, whatever the crowd is doing.",
            "So stand firm, without pride or judging others. Stand in truth and obedience to God, in step with the Holy Spirit."
        ],
        "mv_text": "“You must not follow the crowd in doing wrong.”",
        "mv_citation": "Exodus 23:2a, NLT",
        "prayer": "Father, give me the courage to stand firm in obedience to You, even when those around me compromise. Help me remain faithful without pride or judgment. Amen."
    },
    {
        "date_title": "January 23 | Stay Faithful",
        "core_text": "“And let us not grow weary while doing good, for in due season we shall reap if we do not lose heart.”",
        "core_citation": "Galatians 6:9, NKJV",
        "body": [
            "We often become anxious when we are serving God and nothing around us seems to change. We question God and ourselves, and doubts creep in, because we all want to see the fruit of our service. Still, we must stay faithful.",
            "Daniel remained faithful despite the accusations against him, even when it led him to the lions’ den, and God delivered him. Shadrach, Meshach and Abednego refused to bow when everyone else did. God did not stop them from being thrown into the fire, but He was with them in it, and they were not burnt.",
            "God told Ezekiel plainly that Israel would not listen to him, because they would not listen to God. Yet He promised to strengthen Ezekiel to speak without fear, and the prophet carried out his assignment.",
            "Elijah grew weary and told God that he alone was left. God replied that there were seven thousand others who had not bowed to Baal (1 Kings 19:10–18). You may feel that you are the only one trying to be faithful, but others are doing so too. It helps to find them, and to draw strength from God’s Word.",
            "Your prayers are not wasted because the situation has not yet changed. Waiting does not mean that God has forgotten you; it is part of the process. Do not abandon what He has told you to do because you have not seen results. In due season, you will reap if you do not lose heart."
        ],
        "mv_text": "“Be steadfast, immovable, always abounding in the work of the Lord, knowing that your labour is not in vain in the Lord.”",
        "mv_citation": "1 Corinthians 15:58",
        "prayer": "Father, strengthen me to remain faithful in every season. Help me persevere when results are delayed and trust You while I continue doing what You have called me to do. Amen."
    },
    {
        "date_title": "January 24 | Even Without the Excitement, Keep Going",
        "core_text": "“Therefore, my beloved brethren, be steadfast, immovable, always abounding in the work of the Lord, knowing that your labour is not in vain in the Lord.”",
        "core_citation": "1 Corinthians 15:58, NKJV",
        "body": [
            "In early January, it is easy to obey God. The prayers are fresh and the resolutions are loud. Moreover, we are sure this year will be different. But the days pass, the excitement soon fizzles into the air and life feels ordinary again.",
            "It is when life is ordinary that nobody claps for you anymore. Then prayer feels dry. If it wants to get even more ordinary, Bible reading feels slow, and even the assignment God gave you feels like work. Many people stop here. They still love God, but they have been depending on feelings to keep going.",
            "The things we promised God to start, and those we promised to leave behind, still remain. When the excitement goes, we are tempted to return to old habits and lifestyles. Jesus warned a man who wanted to first say goodbye to his family that no one who puts his hand to the plough and looks back is fit for the kingdom (Luke 9:61–62). Saying goodbye seems harmless, but looking back can keep us from going forward.",
            "Ordinary days are important too. When we prayed, “Lord, make my year fruitful,” we were also praying about them. Most of the year will be made up of such days, and God does deep work in us through ordinary faithfulness.",
            "The same is true of the Christian life. When we first give our lives to Christ, we are eager to do many things. Later, when prayers seem unanswered, we can grow weary. But God remains the same, and He has promised that our labour in Him is not in vain.",
            "So treat every day this year as important. Keep your hand on the plough, keep your eyes ahead and do not look back."
        ],
        "mv_text": "“And let us not grow weary while doing good, for in due season we shall reap if we do not lose heart.”",
        "mv_citation": "Galatians 6:9",
        "prayer": "Father, help me remain steadfast in my walk with You, especially when things are ordinary and boring. Give me strength to remain faithful through these ordinary days and to keep my eyes fixed on the work You have given me. Amen."
    },
    {
        "date_title": "January 25 | When You Fall, Get Up Quickly",
        "core_text": "“For a righteous man may fall seven times and rise again, but the wicked shall fall by calamity.”",
        "core_citation": "Proverbs 24:16, NKJV",
        "body": [
            "Did you know that we have already entered the fourth week of 2027? In other words, we have about 49 weeks left in the New Year? If you’re like other people, you might have already slipped in your resolutions. And while we hope that you’re not like other people, we double hope that any such slipping is not in your walk with God.",
            "But did you know that God is aware that, being a human being, you are liable to slipping once and again? Yes, He is aware. In Proverbs 24:16, the righteous person, the person that God wants you to be, is described as falling seven times. It is not seven literal times but an expression meant to communicate repeated falling. The assuring part of the verse is that the same person rises again.",
            "You would think that the verse engages resilience and being able to bounce back. Some of that is true, but the true intent comes through in 1 John 1:9. Here we are told that “if we confess our sins, God is faithful and just to forgive us and cleanse us from all unrighteousness.” This is how righteous people rise: by refusing to remain in their sin; by confessing it to God quickly.",
            "Please, don’t allow shame become a comfortable habitation whenever you fall. If you yield to it too long, it will keep you away from the God who forgives, our Lord and our Father. So, if you didn’t have it as a resolution before, it’s not too late to add it: if/when I miss the mark this year, I will run to God, confess my misdeeds, and receive help to do better. And may we all do better this year."
        ],
        "mv_text": "“If we confess our sins, He is faithful and just to forgive us our sins and to cleanse us from all unrighteousness.”",
        "mv_citation": "1 John 1:9, NKJV",
        "prayer": "Father, help me rise quickly whenever I fall. Give me a repentant heart that runs to You without delay, receives Your forgiveness, and seeks Your strength to walk in obedience. Amen."
    },
    {
        "date_title": "January 26 | How to Get on People’s Nerves and Please God",
        "core_text": "“Having a good conscience; that, whereas they speak evil of you, as of evildoers, they may be ashamed that falsely accuse your good conversation in Christ.”",
        "core_citation": "1 Peter 3:16",
        "body": [
            "Have you seen people use sayings like, “No one is perfect” and “Too much of anything is bad, including doing right”? It is not a sentiment that gels very well with the counsel of Scripture, which is the word of God. On the contrary, God instructs us through the Bible to seek perfection as children of a perfect Father (Matthew 5:48).",
            "The reason we are bringing this matter to the fore is that as believers in Christ, we are sojourners in this world. Your way, which is the way of God, will almost certainly get on people’s nerves, in which case you will be faced with a choice: to continue living as God expects or to cave in and compromise. You might even quote Ecclesiastes 7:16: “Do not be overly righteous, and do not make yourself too wise—why should you destroy yourself?” No.",
            "Look at how people like Daniel lived among naysayers, even detractors. So honourably did he keep his conduct that rivals searched for a ground of complaint against him and found none. It ought to be the same for us. We ought to live with integrity, always honouring Christ as Lord in our hearts, always ready to give a reason for our hope, and always doing so with gentleness and respect and a good conscience, as 1 Peter 3:15–16 instructs.",
            "There really is no way to live among unbelievers and not offend. Since it is inevitable, we might as well do things God’s way: that is, with integrity, always faithful, giving no room for moral errors or faults, living by clear convictions, even if this invites questions, teasing, suspicion, and accusation. Please, be steady in the faith of our Lord Jesus Christ, whether under public scrutiny or alone."
        ],
        "mv_text": "“Be ye therefore perfect, even as your Father which is in heaven is perfect.”",
        "mv_citation": "Matthew 5:48",
        "prayer": "Father, grant me the grace to remain steadfast in my convictions and live with integrity, even when my obedience to You attracts criticism, suspicion, or opposition. Help me maintain a good conscience and honour Christ in everything I do. Amen."
    },
    {
        "date_title": "January 27 | Trust God to Build You Through Pressure",
        "core_text": "“Knowing this, that the trying of your faith worketh patience. But let patience have her perfect work, that ye may be perfect and entire, wanting nothing.”",
        "core_citation": "James 1:3–4",
        "body": [
            "Try as our people over at the New Age Religion block might, there is no type of food that can make a person suddenly ten times more intelligent than they ever were. And that is just the infusion of more information in the head. What about wisdom and understanding in the heart?",
            "This is why we appreciate the narrative of Daniel and his three friends even more. The records tell us in verse 17 of the first chapter that it was God that gave them learning and skill in all literature and wisdom, then added for Daniel understanding of vision and dreams. When we flip over to the letter of James, we find that this came to be because faith had been tested, and having produced steadfastness (James 1:2–4), wisdom was called into the mix.",
            "Many things we can draw from this, including that by their steadfastness, Daniel and his friends could call on God for wisdom, seeing as they lacked it, and God provided it in abundance. Now this is additional motivation for us to endure when under pressure.",
            "So, no, pressure is not always proof that something is wrong. But all the time, as the Bible teaches us, pressuring times and situations are opportunities to hold on to what we have believed, remain steadfast, and ask for wisdom from God. And because He is faithful, we will experience as much growth in wisdom as we will in character and judgment.",
            "In short, what we are saying is this: when faced with a situation you’re unprepared for, don’t think first of taking the easy way out, especially when that means compromise. Instead, pray for the strength to endure and outlast said difficulty, and for the wisdom to overcome it in flying colours."
        ],
        "mv_text": "“If any of you lack wisdom, let him ask of God, that giveth to all men liberally, and upbraideth not; and it shall be given him.”",
        "mv_citation": "James 1:5",
        "prayer": "Father, help me remain steadfast when I face pressure and difficult situations. Give me the strength to endure without compromising my faith, and grant me the wisdom to navigate every challenge in a way that produces growth in my character and understanding. Amen."
    },
    {
        "date_title": "January 28 | Stay",
        "core_text": "“For ye have need of patience, that, after ye have done the will of God, ye might receive the promise.”",
        "core_citation": "Hebrews 10:36",
        "body": [
            "Every religion, even atheism, markets itself. One of the difficulties we face as Christians when faithfully advertising our faith is convincing others that the same God who can save from fiery furnaces and the wombs of whale prefers us to pass through tough situations and come out strong.",
            "This is what the writer of Hebrews sets out in verses 35 through 36 of the tenth chapter. When we reorder the argument, it becomes: God has promised something; we can receive it only after we have done His will; to do this will, we must endure tribulations; to endure tribulations, we must hold on to our confidence in God and never throw it away.",
            "What counterargument can one have, therefore? Sure, enduring might be difficult but surely this is not the case for being confident in the Lord. More than being an example to others, this is about you: how well you are able to stay and insist on anything simply because God has promised it.",
            "There’s not enough room in this devotional to lay out applications. But there must be something you are trusting God to accomplish or somewhere He has assigned you. Please, stay on that lane.",
            "Draw inspiration from Daniel who, despite arrive in a foreign land under Nebuchadnezzar, was still there 60 years later, still serving, still persisting, still faithful (Daniel 1:21). Please remain faithful in the things of God. Keep in mind that what God wants is not a one-time ‘mega’ obedience but the daily faithfulness that gets steadier and sturdier one day at a time."
        ],
        "mv_text": "“Cast not away therefore your confidence, which hath great recompense of reward.”",
        "mv_citation": "Hebrews 10:35",
        "prayer": "Father, strengthen my heart to remain faithful in the things You have called me to do. Help me hold firmly to Your promises, endure every difficulty, and maintain daily obedience until I receive all that You have prepared for me. Amen."
    },
    {
        "date_title": "January 29 | Set a Monthly Checkpoint",
        "core_text": "“Thus saith the LORD of hosts; Consider your ways.”",
        "core_citation": "Haggai 1:7",
        "body": [
            "In 520 BC, the prophet Haggai spoke to the returned exiles. Finding that the first thing they did was putting their houses in order while leaving God’s temple unfinished, he delivers to them God’s message. He tells them twice, “Consider your ways” (Haggai 1:5, 7). It is the same message we bring to you this fine day.",
            "The Hebrew idiom used in Haggai means to set the heart upon your ways. After doing so, check the results of your doings. For the returnees in Haggai’s time, they had sown much and harvested little (Haggai 1:6). For us, it might be to check how far, hopefully not at all, we have drifted from the plans of God.",
            "True, we are not always, minute by minute, missing the mark of God’s expectations. But there’s a reason the Apostle Paul insists in 2 Corinthians 13:5 that we examine ourselves, checking to see if we are in the faith and if, by extension, Christ is still very present in our thoughts and decisions.",
            "What we are saying is this: a regular diagnosis of your faith is healthy. Have you been careful in making promises, keeping your word, loving the brethren, praying fervently, cherishing the instructions of God, guarding against defilement and corrupt company, and so many other clear injunctions in Scripture?",
            "In essence, you don’t have to stop and search yourself only when you realize that you’re ‘behaving funnily’ or making decisions incompatible with the life of God in you. You can run the diagnosis monthly and ask God for help in areas you find yourself lacking."
        ],
        "mv_text": "“Examine yourselves, whether ye be in the faith; prove your own selves. Know ye not your own selves, how that Jesus Christ is in you, except ye be reprobates?”",
        "mv_citation": "2 Corinthians 13:5",
        "prayer": "Father, help me develop the discipline of regularly examining my life and faith. Open my eyes to areas where I have drifted from Your will, and give me the humility and grace to make the necessary corrections. Help me remain faithful in my thoughts, decisions, relationships, and devotion to You. Amen."
    },
    {
        "date_title": "January 30 | Walk With Someone Who Will Ask",
        "core_text": "“Two are better than one; because they have a good reward for their labour. For if they fall, the one will lift up his fellow: but woe to him that is alone when he falleth; for he hath not another to help him up.”",
        "core_citation": "Ecclesiastes 4:9–10",
        "body": [
            "Today is January 30. Who knows if you’re among those who have already run out of steam with regard to New Year resolutions. Maybe you went a bit further than other people in signing up with accountability cohorts and the like. We show you a more excellent way: in the matters of your relationship with God, walk with brethren who will ask.",
            "The Christian band, Casting Crowns, sang that drifting from God is like a slow fade, and that people never crumble in a day. We can add to their words Ecclesiastes 4:9–10: that it is difficult for people to crumble when they have others beside them, holding them up.",
            "You have probably heard it many times by now, but it is true: you can walk through even the valley of death as long as there is someone there with you. Why not apply this to your plans for the year, especially those related to God and the things of God?",
            "For one person, this might mean sharing your 2027 commitment with someone else and agreeing on periods of checking in. For someone else, it might be having prayer partners and regular prayer times with someone else. Whichever category you fall into, don’t walk alone."
        ],
        "mv_text": "“And let us consider one another to provoke unto love and to good works.”",
        "mv_citation": "Hebrews 10:24",
        "prayer": "Father, help me build meaningful relationships with fellow believers who will encourage me, strengthen my faith, and hold me accountable in my walk with You. Give me the humility to receive correction and the commitment to support others as well. May I never walk alone in my pursuit of You. Amen."
    },
    {
        "date_title": "January 31 | Step Forward Into the Year Under God’s Keeping",
        "core_text": "“Now unto him that is able to keep you from falling, and to present you faultless before the presence of his glory with exceeding joy.”",
        "core_citation": "Jude 1:24",
        "body": [
            "What a blessing it is to know that days come to an end, that there will be an evening and a morning, a new day. This month, we saw ourselves in Jotham preparing his ways before God. We also found ourselves in Daniel resolving to keep himself clean. What better way to end January 2027 than by having Jude 24–25 read over us?",
            "That part of the letter of Jude is a doxology to God. It speaks of the God “who is able to keep you from stumbling and to present you blameless before the presence of His glory with great joy.” Given that Jude asks us to keep ourselves in the love of God (verse 21), he now assures us that God is able to keep us. In other words, we should do our part because, surely, God will do His own.",
            "As with every year on the modern calendar, there are still eleven months to go. Your path is yours to walk. God will not exactly force you into knowing, believing, doing, having, being anything. But God is committing to doing His part in keeping you from falling.",
            "Know this and walk in certain assurance: dear believer in Christ, God is with you. May we live under the umbrella of God’s covering the rest of this year, believing much, performing much, achieving much, all to the glory of His name! Amen!"
        ],
        "mv_text": "“Keep yourselves in the love of God, looking for the mercy of our Lord Jesus Christ unto eternal life.”",
        "mv_citation": "Jude 1:21",
        "prayer": "Father, thank You for Your faithfulness and for Your power to keep me from falling. As I step into the remaining months of this year, help me remain in Your love and walk faithfully in Your ways. Strengthen me to do my part, trusting You to preserve me and present me blameless before Your glory. May my life bring glory to Your name. Amen."
    }
]


def set_modern_word_compatibility(doc):
    """Upgrades document compatibility mode from Word 2007 (12) to modern Word (15)."""
    settings = doc.settings.element
    compat = settings.find(qn('w:compat'))
    if compat is None:
        compat = OxmlElement('w:compat')
        settings.append(compat)

    # Update existing compatibilityMode setting if present, otherwise create it
    for setting in compat.findall(qn('w:compatSetting')):
        if setting.get(qn('w:name')) == 'compatibilityMode':
            setting.set(qn('w:val'), '15')
            return

    compat_setting = OxmlElement('w:compatSetting')
    compat_setting.set(qn('w:name'), 'compatibilityMode')
    compat_setting.set(qn('w:uri'), 'http://schemas.microsoft.com/office/word')
    compat_setting.set(qn('w:val'), '15')
    compat.append(compat_setting)


# Create Word Document & Upgrade Compatibility
doc = Document()
set_modern_word_compatibility(doc)

# Set document properties
props = doc.core_properties
props.author = "Mosi Gomina"
props.title = "Still Waters Daily Devotional — January 2027 Edition"
props.subject = "January 2027 Daily Devotional (Making a Straight Path for Our Feet)"
props.comments = ""  # Clears "generated by python-docx"
props.created = datetime.now(timezone.utc)
props.modified = datetime.now(timezone.utc)


# Helper function for spacing lines in Helvetica 24pt with 1.15 spacing and space after
def add_blank_24(doc, space_after=Pt(8)):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = space_after
    run = p.add_run("")
    run.font.name = 'Helvetica'
    run.font.size = Pt(24)
    return p


# 1. Three lines before "Still Waters" (Helvetica 24, 1.15, with space after)
for _ in range(3):
    add_blank_24(doc, space_after=Pt(8))

# 2. "Still Waters" (Helvetica 26, 1.15)
p_still_waters = doc.add_paragraph()
p_still_waters.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_still_waters.paragraph_format.line_spacing = 1.15
p_still_waters.paragraph_format.space_after = Pt(6)
run_sw = p_still_waters.add_run("Still Waters")
run_sw.font.name = 'Helvetica'
run_sw.font.size = Pt(26)
run_sw.font.color.rgb = RGBColor(0, 0, 0)

# 3. "Daily Devotional" (Helvetica 26, 1.15)
p_daily_dev = doc.add_paragraph()
p_daily_dev.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_daily_dev.paragraph_format.line_spacing = 1.15
p_daily_dev.paragraph_format.space_after = Pt(6)
run_dd = p_daily_dev.add_run("Daily Devotional")
run_dd.font.name = 'Helvetica'
run_dd.font.size = Pt(26)
run_dd.font.color.rgb = RGBColor(0, 0, 0)

# 4. Two empty lines of Helvetica 24
for _ in range(2):
    add_blank_24(doc, space_after=Pt(8))

# 5. "January 2027 Edition" as Heading 1 (Helvetica 24, 1.15)
p_month_heading = doc.add_heading(level=1)
p_month_heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_month_heading.paragraph_format.line_spacing = 1.15
p_month_heading.paragraph_format.space_after = Pt(6)
run_month = p_month_heading.add_run("January 2027 Edition")
run_month.bold = False
run_month.font.name = 'Helvetica'
run_month.font.size = Pt(24)
run_month.font.color.rgb = RGBColor(0, 0, 0)

# 6. "(Making a Straight Path for Our Feet)" (Helvetica 24, 1.15)
p_subtitle = doc.add_paragraph()
p_subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_subtitle.paragraph_format.line_spacing = 1.15
p_subtitle.paragraph_format.space_after = Pt(6)
run_sub = p_subtitle.add_run("(Making a Straight Path for Our Feet)")
run_sub.font.name = 'Helvetica'
run_sub.font.size = Pt(24)
run_sub.font.color.rgb = RGBColor(0, 0, 0)

# 7. One extra Helvetica 24 line before page break
add_blank_24(doc, space_after=Pt(8))

# 8. Page break before Day 1
doc.add_page_break()

# Loop through all 31 entries
for i, entry in enumerate(january_devotionals):
    # 1. TITLE as True Heading 2 (Centered, Bold, 1.15 Spacing, 12pt Space After)
    p_title = doc.add_heading(level=2)
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.line_spacing = 1.15
    p_title.paragraph_format.space_after = Pt(12)

    run_title = p_title.add_run(entry["date_title"])
    run_title.bold = True
    run_title.font.name = 'Arial'
    run_title.font.size = Pt(14)
    run_title.font.color.rgb = RGBColor(0, 0, 0)

    # 2. CORE SCRIPTURE PASSAGE (Italicised, Left-aligned, 1.15 Spacing, 0 Space After)
    p_core = doc.add_paragraph()
    p_core.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_core.paragraph_format.line_spacing = 1.15
    p_core.paragraph_format.space_after = Pt(0)

    run_core = p_core.add_run(entry["core_text"])
    run_core.italic = True
    run_core.font.name = 'Arial'
    run_core.font.size = Pt(11)

    # 3. CORE SCRIPTURE CITATION (Right-Justified, 1.15 Spacing, 0 Space Before, 12pt Space After)
    p_core_cite = doc.add_paragraph()
    p_core_cite.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_core_cite.paragraph_format.line_spacing = 1.15
    p_core_cite.paragraph_format.space_before = Pt(0)
    p_core_cite.paragraph_format.space_after = Pt(12)

    run_cite = p_core_cite.add_run(f"({entry['core_citation']})")
    run_cite.font.name = 'Arial'
    run_cite.font.size = Pt(11)

    # 4. BODY PARAGRAPHS (Justified, 1.15 Spacing, 10pt Space After)
    for paragraph in entry["body"]:
        p_body = doc.add_paragraph()
        p_body.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_body.paragraph_format.line_spacing = 1.15
        p_body.paragraph_format.space_after = Pt(10)

        run_body = p_body.add_run(paragraph)
        run_body.font.name = 'Arial'
        run_body.font.size = Pt(11)

    # 5. MEMORY VERSE (Centered, Single-Line Spacing)
    p_mv_head = doc.add_paragraph()
    p_mv_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_mv_head.paragraph_format.line_spacing = 1.0
    p_mv_head.paragraph_format.space_before = Pt(14)
    p_mv_head.paragraph_format.space_after = Pt(2)

    run_mv_head = p_mv_head.add_run("MEMORY VERSE")
    run_mv_head.font.name = 'Arial'
    run_mv_head.font.size = Pt(11)

    p_mv_text = doc.add_paragraph()
    p_mv_text.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_mv_text.paragraph_format.line_spacing = 1.0
    p_mv_text.paragraph_format.space_after = Pt(0)

    run_mv_text = p_mv_text.add_run(entry["mv_text"])
    run_mv_text.font.name = 'Arial'
    run_mv_text.font.size = Pt(11)

    p_mv_cite = doc.add_paragraph()
    p_mv_cite.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_mv_cite.paragraph_format.line_spacing = 1.0
    p_mv_cite.paragraph_format.space_before = Pt(0)
    p_mv_cite.paragraph_format.space_after = Pt(14)

    run_mv_cite = p_mv_cite.add_run(f"({entry['mv_citation']})")
    run_mv_cite.font.name = 'Arial'
    run_mv_cite.font.size = Pt(11)

    # 6. PRAYER (Centered, Single-Line Spacing)
    p_prayer_head = doc.add_paragraph()
    p_prayer_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_prayer_head.paragraph_format.line_spacing = 1.0
    p_prayer_head.paragraph_format.space_after = Pt(2)

    run_p_head = p_prayer_head.add_run("PRAYER")
    run_p_head.font.name = 'Arial'
    run_p_head.font.size = Pt(11)

    p_prayer_body = doc.add_paragraph()
    p_prayer_body.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_prayer_body.paragraph_format.line_spacing = 1.0
    p_prayer_body.paragraph_format.space_before = Pt(0)
    p_prayer_body.paragraph_format.space_after = Pt(24)

    run_p_body = p_prayer_body.add_run(entry["prayer"])
    run_p_body.font.name = 'Arial'
    run_p_body.font.size = Pt(11)

    # Page break after every entry except the last one
    if i < len(january_devotionals) - 1:
        doc.add_page_break()

# Save Word Document
file_path = "2027 January Still Waters.docx"
doc.save(file_path)
print(f"Successfully generated '{file_path}'!")

# Convert DOCX to PDF with Heading Bookmarks enabled
pdf_path = "2027 January Still Waters.pdf"
word = win32com.client.DispatchEx("Word.Application")
word.Visible = False
try:
    docx_abs = os.path.abspath(file_path)
    pdf_abs = os.path.abspath(pdf_path)
    doc_word = word.Documents.Open(docx_abs)
    # ExportFormat=17 (PDF), CreateBookmarks=1 (wdExportCreateHeadingBookmarks)
    doc_word.ExportAsFixedFormat(
        OutputFileName=pdf_abs,
        ExportFormat=17,
        OpenAfterExport=False,
        OptimizeFor=0,
        CreateBookmarks=1,
    )
    doc_word.Close(False)
    print(f"Successfully generated '{pdf_path}' with bookmarks!")
finally:
    word.Quit()

# Convert devotionals directly to formatted EPUB using ebooklib
epub_path = "2027 January Still Waters.epub"
book = epub.EpubBook()

book.set_identifier("still-waters-january-2027")
book.set_title("Still Waters Daily Devotional — January 2027 Edition")
book.set_language("en")
book.add_author("Mosi Gomina")

title_page = epub.EpubHtml(
    title="January 2027 Edition",
    file_name="edition_january_2027.xhtml",
    lang="en",
)
title_page.content = """<?xml version='1.0' encoding='utf-8'?>
<html xmlns="http://www.w3.org/1999/xhtml">
<head><title>January 2027 Edition</title></head>
<body style="font-family: Arial, Helvetica, sans-serif; color: #000000; text-align: center; margin: 2em 1em;">
    <p style="font-size: 1.2em; font-weight: bold; margin-bottom: 0.4em;">Still Waters Daily Devotional</p>
    <h1 style="font-size: 1.15em; font-weight: normal; text-align: center; margin: 0.4em 0;">January 2027 Edition</h1>
    <p style="font-size: 1em; font-style: italic; margin-top: 0.4em;">(Making a Straight Path for Our Feet)</p>
</body>
</html>"""
book.add_item(title_page)

daily_chapters = []
for day_num, entry in enumerate(january_devotionals, start=1):
    chapter = epub.EpubHtml(
        title=entry["date_title"],
        file_name=f"day_{day_num:02d}.xhtml",
        lang="en",
    )
    paragraphs_html = "\n".join(
        f'<p style="text-align: left; line-height: 1.35; margin: 0 0 0.7em 0;">{para}</p>'
        for para in entry["body"]
    )
    chapter.content = f"""<?xml version='1.0' encoding='utf-8'?>
<html xmlns="http://www.w3.org/1999/xhtml">
<head><title>{entry["date_title"]}</title></head>
<body style="font-family: Arial, Helvetica, sans-serif; color: #000000; margin: 0.8em;">
    <h2 style="font-size: 1.2em; font-weight: bold; color: #000000; text-align: center; margin: 0.4em 0 0.8em 0;">{entry["date_title"]}</h2>
    <p style="font-style: italic; text-align: left; line-height: 1.3; margin: 0 0 0.15em 0;">{entry["core_text"]}</p>
    <p style="text-align: right; line-height: 1.3; margin: 0 0 0.8em 0;">({entry["core_citation"]})</p>
    {paragraphs_html}
    <div style="text-align: center; margin: 1em 0;">
        <p style="font-weight: bold; margin: 0 0 0.2em 0;">MEMORY VERSE</p>
        <p style="margin: 0; line-height: 1.3;">{entry["mv_text"]}<br/>({entry["mv_citation"]})</p>
    </div>
    <div style="text-align: center; margin: 1em 0;">
        <p style="font-weight: bold; margin: 0 0 0.2em 0;">PRAYER</p>
        <p style="margin: 0; line-height: 1.3;">{entry["prayer"]}</p>
    </div>
</body>
</html>"""
    book.add_item(chapter)
    daily_chapters.append(chapter)

# Pass the EpubHtml objects directly so ebooklib links NCX + Nav cleanly
book.toc = (
    title_page,
    (epub.Section("January 2027 Edition"), tuple(daily_chapters)),
)

book.add_item(epub.EpubNcx())
book.add_item(epub.EpubNav())
book.spine = [title_page] + daily_chapters

epub.write_epub(epub_path, book)
print(f"Successfully generated '{epub_path}' with Table of Contents!")
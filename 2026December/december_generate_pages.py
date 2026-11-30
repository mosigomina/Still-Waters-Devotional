import html
import os

december_devotionals = [
    {
        "day": 1,
        "title": "It Begins with God",
        "opening": "“Oh, give thanks to the Lord, for He is good! For His mercy endures forever.” (Psalm 136:1, NKJV)",
        "body": [
            "Unbelievers, especially those who style themselves as thinkers and atheists, are often quick to point out that Christians have a need-to-worship complex. In their opinion, it is as if believers in Christ Jesus are so deluded that they want to give the credit for every good thing to God.",
            "It so happens that being grateful is a human thing. But the reason we are especially grateful as Christians is that we recognise the love of God and see it as His divinely enduring character, and that makes us very appreciative. After all, where are we going to find another being, divine or otherwise, who will patiently tolerate our continual wrongs and troubles?",
            "Therefore, let us begin this month by recognising that at the base of everything, God is good, and we cannot be ungrateful while we are always exposed to the radiance of His goodness. Life, this mysteriously wonderful thing that differentiates us from inanimate things, is from Him. And life, eternal life, that marvellous gift that qualifies us to have a seat with God at the end of days, is also from Him.",
            "If for nothing else, spend some time thanking God for God: for His enduring love, His enduring presence, His continuing truth, His continuing promises, for all that is good, for all He has given. Let us thank God. Let us thank God."
        ],
        "mv_text": "“Oh, give thanks to the God of heaven! For His mercy endures forever.”",
        "mv_citation": "Psalm 136:26, NKJV",
        "prayer": "Lord, we thank You for who You are, for Your enduring love, and for every good thing You have given. Amen."
    },
    {
        "day": 2,
        "title": "The Command to Give Thanks",
        "opening": "“In everything give thanks; for this is the will of God in Christ Jesus for you.” (1 Thessalonians 5:18, NKJV)",
        "body": [
            "Of the many ways we employ to understand God, one of the most convenient and immediately rewarding is contrasting Him with ourselves. We say, “If even human beings can do such and such, how much more God!” It is not an erroneous approach; even the Lord Jesus used it (Luke 11:13). However, it must be used carefully. Why? Because of Bible verses like 1 Thessalonians 5:18.",
            "The verse announces the will of God for us in Christ Jesus: to give thanks in everything. An outsider can look at it and declare, “What a God! He likes it when people thank Him. What kind of God is that? Even human beings know enough not to be full of themselves like that!” But such a view is wrong.",
            "No human being got up one day and created the universe! No human being decided, “Hmm, I will give my beloved Son for the offences of humankind, so they can know me and live with me forever.” Therefore, whether in terms of ability, willingness, or goodness, any contrast of God and man quickly falls apart.",
            "Knowing these things, what sort of children would we be if we failed to honour our Father in this? What sort of servants, if we failed to obey our only Lord and Master?",
            "If He has said that it pleases Him that we give thanks to Him in everything, then we will! As Ephesians 5:20 so beautifully puts it, we will be “always giving thanks for all things in the name of our Lord Jesus Christ to our God and Father.” (NASB 2020)"
        ],
        "mv_text": "“And whatever you do in word or deed, do all in the name of the Lord Jesus, giving thanks to God the Father through Him.”",
        "mv_citation": "Colossians 3:17, NKJV",
        "prayer": "Father, You have told us to give thanks in everything. Give us thankful hearts that obey You gladly. In Jesus’ name. Amen."
    },
    {
        "day": 3,
        "title": "The Ungrateful Nine",
        "opening": "Jesus asked, “Didn’t I heal ten men? Where are the other nine?” (Luke 17:17, NLT)",
        "body": [
            "Continuing yesterday’s discussion on why we must learn to offer thanksgiving to God, today’s anchor text introduces us to ten lepers who asked the Lord Jesus to show them mercy, and He healed them. The process by which He healed them is by itself very interesting: He gave them an instruction, and they followed it, becoming healed in the process.",
            "Obeying Christ Jesus is certainly something that pleases God. This is established in the transfiguration passages (Matthew 17:5, Mark 9:7, and Luke 9:35) and many other places. But if there is ever an example of superficial obedience, the kind we express so we can get something quickly from God, the nine lepers who failed to return to give thanks to the Lord Jesus are a prime one.",
            "This is a favourite passage with Bible teachers who want to help us see that God knows exactly what He has given out and to whom. For the Lord to ask, “Where are the other nine?” implies that He expected all those who had received something from Him to return and express thanksgiving.",
            "This is all we have to tell you today: if you have received anything at all from God (which you definitely have if you are alive, human, able to read, and a believer in Christ Jesus), you owe God thanks. Therefore, whenever you are reminded of the gifts of God, make it a habit to turn to Him and say, very simply but from the heart, “Thank You!” These things count with God."
        ],
        "mv_text": "“It is good to give thanks to the Lord, and to sing praises to Your name, O Most High.”",
        "mv_citation": "Psalm 92:1, NKJV",
        "prayer": "Lord Jesus, forgive us for the times we received from You and did not return. Make us quick to say thank You. Amen."
    },
    {
        "day": 4,
        "title": "The Root of Ingratitude",
        "opening": "“Although they knew God, they did not glorify Him as God, nor were thankful, but became futile in their thoughts, and their foolish hearts were darkened.” (Romans 1:21, NKJV)",
        "body": [
            "Ingratitude shows itself in the failure to say “thank you”, and it marks the beginning of a spiritual decline. In our main Bible reference today, although people knew God, they neither glorified Him as God nor gave Him thanks. Notice how the absence of gratitude was connected to the darkening of their hearts and the distortion of their thinking, suggesting that ingratitude is a spiritual condition, more than a character flaw, that gradually shifts our focus from the Giver to the gifts.",
            "When we become so familiar with God’s blessings that we stop acknowledging His hand in them, pride begins to take root, and we slowly lose our consciousness of Him. A thankful heart, on the other hand, keeps us spiritually grounded and continually conscious of God’s presence.",
            "What thanksgiving does is remind us that we are recipients of grace, and that our own strength has produced none of what we have. It keeps our hearts humble, our faith alive, and our relationship with God intimate. The danger of ingratitude is that it makes us focus so much on what we lack that we become blind to the goodness of the One who has sustained us.",
            "Never allow unanswered prayers to make you forget answered ones, or present challenges to erase the memories of past victories. Gratitude responds to what God has done, and it is also a posture of the heart that keeps us close to Him."
        ],
        "mv_text": "“Bless the Lord, O my soul, and forget not all His benefits.”",
        "mv_citation": "Psalm 103:2, NKJV",
        "prayer": "Father, keep us from the slow drift of ingratitude. Give us humble, thankful hearts that stay close to You. Amen."
    },
    {
        "day": 5,
        "title": "He Is Good",
        "opening": "“For the Lord is good and his love endures forever; his faithfulness continues through all generations.” (Psalm 100:5, NIV)",
        "body": [
            "The goodness of God is His very nature. His goodness stays the same whether things are going well with us or life takes an unpleasant turn. Today’s anchor text emphasises the simple truth that the Lord is good, His mercy is everlasting, and His faithfulness endures through every generation.",
            "Are our circumstances difficult? As long as God is good, we can still give thanks. Have we become preoccupied with the things we are waiting for and thus forgotten to acknowledge the goodness of the One who has kept us? Let us not become like those who measure God’s goodness by what He gives, forgetting that His very nature is goodness.",
            "Thanksgiving, therefore, should rest on the unchanging character of God, however perfect or imperfect our circumstances may be. Whether He has answered all our prayers, provided all our needs, and turned all our situations around, or has done none of it yet, we give thanks because He is God, and He is good.",
            "There will be seasons when the answers are delayed, the journey is uncertain, and the heart is burdened, but none of these changes who God is. A heart that understands God’s goodness will always find a reason to worship, even in the middle of unanswered questions.",
            "Today, let your gratitude be rooted in who God is as well as in what He has done. He is good all the time, and that alone is reason enough to give Him thanks."
        ],
        "mv_text": "“Enter his gates with thanksgiving and his courts with praise; give thanks to him and praise his name.”",
        "mv_citation": "Psalm 100:4, NIV",
        "prayer": "Lord, You are good, always. We rest out thanks on who You are, not only on what You give. Amen."
    },
    {
        "day": 6,
        "title": "New Every Morning",
        "opening": "“Because of the Lord’s great love we are not consumed, for his compassions never fail. They are new every morning; great is your faithfulness.” (Lamentations 3:22–23, NIV)",
        "body": [
            "The book of Lamentations is a strange place to find the confession of the prophet Jeremiah that doubles as our anchor text today. Why? Because the book documents the prophet’s grief over the destruction of Jerusalem and Solomon’s Temple by the Babylonians, the severe suffering of the people of Judah, and the sin and rebellion of the entire nation against God.",
            "Even so, the prophet recognises that there is a difference between the nation’s present condition and true devastation and destruction. He acknowledges that God is the One keeping things from getting worse, sending out streams of mercy on a daily basis.",
            "We experience the same every day. The spoken promises of God (some of which we do not merit at all) still reach us and rest on us because God has so commanded them. The apostle Paul said it best: “If we are faithless, He remains faithful; He cannot deny Himself” (2 Timothy 2:13, NKJV).",
            "God is the best kind of father anybody can have, the best kind of teacher, the best kind of judge, the best kind of master. He does not change His attitude towards us simply because of the things we do. He is full of mercy and abounding in compassion towards all that He has made.",
            "Again and again, we should try to take our eyes off the blessings of God alone and focus on His nature, grateful that His faithfulness is constant. It is because of this that with every rising sun, He renews His mercy over us."
        ],
        "mv_text": "“Oh, satisfy us early with Your mercy, that we may rejoice and be glad all our days!”",
        "mv_citation": "Psalm 90:14, NKJV",
        "prayer": "Father, thank You for mercies that are new every morning and for a faithfulness that never changes. In Jesus’ name. Amen."
    },
    {
        "day": 7,
        "title": "Mercy and Patience",
        "opening": "“However, for this reason I obtained mercy, that in me first Jesus Christ might show all longsuffering, as a pattern to those who are going to believe on Him for everlasting life.” (1 Timothy 1:16, NKJV)",
        "body": [
            "God is the Giver of every good and perfect gift. The things He gives us are in keeping with His Person. For this, we ought to be grateful and walk about with a heart of gratitude, yet this is rarely the case, even for us believers in Christ Jesus.",
            "The root of this anomaly is that we find it hard to quantify the blessings of God that are not material in nature. However, carefully observing things, what we find is that these non-material blessings are the greatest we have received, and chief among them are mercy and patience.",
            "That God bears long with us, even when He has the power to destroy us irreparably, is a huge blessing that we tend to ignore. Life does not answer to our wit. We are alive today because the blood of Jesus continues to cry out for mercy and forgiveness on our behalf, and no sweet-talking of ours could ever get us out of the courtroom of God’s judgment.",
            "In Psalm 103, the psalmist expresses his thanksgiving in a clear sequence: he lists the forgiveness of sins first among the benefits we have received, before going on to the others. Drawing from this, we ought to carry our thanksgiving from the invisible blessings to the visible ones."
        ],
        "mv_text": "“Oh, give thanks to the Lord, for He is good! For His mercy endures forever.”",
        "mv_citation": "Psalm 107:1, NKJV",
        "prayer": "Father, thank You for Your tender mercies and patience that have kept me this far. May they endure forever in my life. In Jesus’ name. Amen."
    },
    {
        "day": 8,
        "title": "His Abiding Presence",
        "opening": "“…and lo, I am with you always, even to the end of the age.” Amen. (Matthew 28:20, NKJV)",
        "body": [
            "The presence of God, whether felt or not, is one of the greatest blessings we have through Christ Jesus. The truth that God dwells in our hearts by His Spirit is so powerful that it ought to make us break out in song.",
            "Life has many twists and turns, and even our best calculations and plans cannot guarantee total certainty. However, in Psalm 46, the psalmist calls God a “very present help in trouble.” Once this revelation settled in his heart, he declared that even if the earth were removed and the mountains cast into the sea, he would not fear. He saw the problems around him clearly, yet the Lord who was with him had been so magnified in his eyes that God had become too big to ignore.",
            "No wonder Jeremiah said, “The Lord is with me as a mighty, awesome One” (Jeremiah 20:11).",
            "The point of today’s devotional is this: God is with us. Life will throw things at us, but as we continually thank God for His presence, He becomes magnified in our hearts and gives us peace in the middle of any storm."
        ],
        "mv_text": "“Yea, though I walk through the valley of the shadow of death, I will fear no evil; for You are with me; Your rod and Your staff, they comfort me.”",
        "mv_citation": "Psalm 23:4, NKJV",
        "prayer": "Father, thank You for always being with me. Help me maintain a heart of gratitude through every season of my life. In Jesus’ name. Amen."
    },
    {
        "day": 9,
        "title": "The Power of the Gospel",
        "opening": "“For I am not ashamed of the gospel of Christ, for it is the power of God to salvation for everyone who believes, for the Jew first and also for the Greek.” (Romans 1:16, NKJV)",
        "body": [
            "The Gospel is the message of God’s greatest demonstration of love towards humanity. In it, we find that a holy and just God sent His Son to become the Lamb who atones for all our wrongs, so that we, who were once children of disobedience destined for doom, might be ransomed and transferred into the Kingdom of His love.",
            "Once this truth settles in our hearts and we behold the glory of God’s grace, we can declare, like the children of Israel, that the Lord has turned our captivity around, and for this cause we are glad. As the psalmist wrote, “Oh, that men would give thanks to the Lord for His goodness… For He has broken the gates of bronze, and cut the bars of iron in two” (Psalm 107:15–16).",
            "The Gospel is so powerful that once it has transformed a soul, that person needs no other plea, for the blood of Jesus has fully satisfied the wrath of God. It is with this posture of heart that we should go out proclaiming the Gospel of our salvation.",
            "Like the woman who met Jesus at the well, let us run into the city rejoicing and shouting, “Come, see a Man!” Let those who are far off hear that the Lord has done great things for us and has extended to them an invitation into His family."
        ],
        "mv_text": "“Blessed are those whose lawless deeds are forgiven, and whose sins are covered; blessed is the man to whom the Lord shall not impute sin.”",
        "mv_citation": "Romans 4:7–8, NKJV",
        "prayer": "Father, thank You for the gift of salvation. Help me to pass it on boldly to others. In Jesus’ name. Amen."
    },
    {
        "day": 10,
        "title": "The Unspeakable Gift",
        "opening": "“Thanks be unto God for his unspeakable gift.” (2 Corinthians 9:15, KJV)",
        "body": [
            "Here in today’s anchor text, the word ‘unspeakable’ describes something that words cannot properly express. It carries no suggestion of something that must go unsaid.",
            "The unspeakable gift spoken about in Scripture is the gift of Christ. What words could convey the full weight of an infinite God, God the Son, taking on human flesh and the sins of humanity? The Bible says that the one who has a sinless nature, the very source of our description of goodness and standard of holiness, became sin for all of humanity. He did this so that we might become righteous (2 Corinthians 5:21).",
            "The gift that God bestowed on humanity means that we are called to come boldly to His throne of grace. We have been given new identities, saved from the path of destruction and rotten darkness. Our souls might have remained like a dilapidated house whose end is destruction, yet we have been given the opportunity and the help to become better and better each passing day.",
            "The unspeakable gift of Christ has given us eternal life, a Comforter and Helper, and much more. We have become partakers of a glorious inheritance."
        ],
        "mv_text": "“For God so loved the world that He gave His only begotten Son, that whoever believes in Him should not perish but have everlasting life.”",
        "mv_citation": "John 3:16, NKJV",
        "prayer": "Father, thank You for Your love and for Your unspeakable gift. I am grateful to be with You all the days of my life. Amen."
    },
    {
        "day": 11,
        "title": "Redeemed and Forgiven",
        "opening": "“He has delivered us from the power of darkness and conveyed us into the kingdom of the Son of His love, in whom we have redemption through His blood, the forgiveness of sins.” (Colossians 1:13–14, NKJV)",
        "body": [
            "Our redemption and forgiveness came with a price, a price we did not pay—and could not have paid. While proper Christian doctrine teaches holy living, we must understand that good deeds are not the reason for our redemption—the work of Christ alone is.",
            "Today’s core Bible text tells us it is God who qualified us to become partakers of the inheritance of the saints in the light. In short, God has qualified us.",
            "We have also been given a new identity as citizens of Christ’s kingdom, with the assurance that we are no longer under the power of darkness.",
            "Many out there are hiding from the Lord. They want to believe, yet they cannot see anything they could do to wash away the misdeeds and evils of their past, and so they are resigned and left feeling hopeless. The answer is Jesus.",
            "We thank the Lord that He is the foremost answer. For what hope would many have had, people like Paul and the Samaritan woman?"
        ],
        "mv_text": "“As far as the east is from the west, so far has He removed our transgressions from us.”",
        "mv_citation": "Psalm 103:12, NKJV",
        "prayer": "Lord, thank You for delivering me from the power of darkness and the coming destruction of my soul. In Jesus’ name. Amen."
    },
    {
        "day": 12,
        "title": "The Word That Still Speaks",
        "opening": "“But the word of the Lord endures forever. Now this is the word which by the gospel was preached to you.” (1 Peter 1:25, NKJV)",
        "body": [
            "The Bible has been described by different people as various things: a historical document, false claims and lies written down, anti-science, oppressive, and so on. Beyond all of these, the Bible is the Word of God, and the Word of God is not ordinary.",
            "It had several authors, used by God through many ages, and it holds hundreds and hundreds of stories. All of these are described as living and active. No matter what era a person lives in, the Word of the Lord remains effective. In the beginning, the Lord spoke and all that He said came to be.",
            "Peter says that even our regeneration is the result of God’s word (1 Peter 1:23). The gospel we hear and keep in our hearts saves us (Romans 10:10). No part of the human being is out of reach of God’s word, and it works in us as thoroughly as we allow.",
            "In our time and age, we see God’s word speak to many, convicting, delivering, restoring hope, granting peace, giving strength, and helping people find their identity. Until Christ returns, it will continue to speak. Why? Because it is eternal. The world will pass away, yet the word of God will endure. God Himself has placed an eternal and living value on His word."
        ],
        "mv_text": "“For the word of God is living and powerful, and sharper than any two-edged sword, piercing even to the division of soul and spirit, and of joints and marrow, and is a discerner of the thoughts and intents of the heart.”",
        "mv_citation": "Hebrews 4:12, NKJV",
        "prayer": "Lord, thank You for Your word that will never fade. Help me to put my trust in it and see how powerful it is. Amen."
    },
    {
        "day": 13,
        "title": "The Spirit Within Us",
        "opening": "“And I will pray the Father, and He will give you another Helper, that He may abide with you forever, even the Spirit of truth… for He dwells with you and will be in you.” (John 14:16–17, NKJV)",
        "body": [
            "Among the grandest of God’s kindnesses towards us, the gift of His Spirit stands out easily. God Himself dwells within us, and we get to live actively, taking instructions and promptings from Him.",
            "This, my brethren, separates us from the world. Besides being saved and washed by the blood, we have been given the promise of a life to come, and the Holy Spirit, a foretaste of the glory ahead. We need to worry no more about the future, for our eternity is secured.",
            "The Holy Spirit assures us of eternity with Christ, and He also helps us walk daily, ensuring that we are conformed to that image. Every moment we choose to live by His Spirit and deny and mortify the flesh, we grow as children of the light.",
            "Blessed be our God for His kindness. He saved us by His Son, and He continues to save us by His Spirit till the day He returns."
        ],
        "mv_text": "“The Spirit is God’s guarantee that he will give us the inheritance he promised and that he has purchased us to be his own people. He did this so we would praise and glorify him.”",
        "mv_citation": "Ephesians 1:14, NLT",
        "prayer": "Lord, thank You for Your Holy Spirit who dwells in me. Help me to walk in obedience and never grieve Him. Amen."
    },
    {
        "day": 14,
        "title": "Adopted into the Family",
        "opening": "“The Spirit Himself bears witness with our spirit that we are children of God.” (Romans 8:16, NKJV)",
        "body": [
            "There are many perks of belonging to the right family: you would have all your needs met, along with people who genuinely love and care for you. Generally speaking, you would have a comfortable life here on earth. But while you could not decide which family you would be born into, you made (and can make) the decision to be part of God’s family.",
            "This is a huge deal. You get to call the One who made the world, whose wisdom cannot be fathomed and who has control over life and death, “Father.”",
            "Even more beautiful is that He responds, because He sent out an invitation to all the world, and you were drawn in.",
            "You may have been in this family for years, but never forget that it took the death of a righteous God-Man to earn you access into this Kingdom. Be grateful for it. Tell the Lord how grateful you are. Never get to the point where you trivialise so great a salvation. Never forget that you were blood-bought."
        ],
        "mv_text": "“But when the fullness of the time had come, God sent forth His Son, born of a woman, born under the law, to redeem those who were under the law, that we might receive the adoption as sons.”",
        "mv_citation": "Galatians 4:4–5, NKJV",
        "prayer": "Lord, thank You for saving me and making me part of Your family. Help me to remain with You in this world and for all eternity. Amen."
    },
    {
        "day": 15,
        "title": "The Open Door of Prayer",
        "opening": "“Let us therefore come boldly to the throne of grace, that we may obtain mercy and find grace to help in time of need.” (Hebrews 4:16, NKJV)",
        "body": [
            "Our experience of prayer can make it seem that nothing has changed in how we pray compared with the fathers in the Law and Prophets. God is still the detached One to whom we make supplication, we are His distant supplicants, and our insufficiencies are the basis for our supplication. We need to look at this again.",
            "In the Gospels, especially John’s, the Lord Jesus urged His disciples never to shrink from praying, insisting that God does not take offence at prayers from His children, and that His name is an anchor (John 16:24). Yet if His Name only slightly opened the door to God, His Sacrifice has removed even the hinges from that door.",
            "Thanks to this Sacrifice, Christ Jesus, Who is closest to the Father in every way imaginable, has become our High Priest (Hebrews 4:14–16). If before we had to cry aloud for our voices to echo in God’s palace room, now we need only be born again, and our words in prayer go straight from our hearts through our lips to the heart of God.",
            "This is a privilege never before seen. Who would have thought that God would bind Himself so tightly to His creation? That is exactly what we have now: a relationship with God, and His ears in prayer every hour of the day. For this, God is worthy of our thanksgiving."
        ],
        "mv_text": "“Until now you have asked nothing in My name. Ask, and you will receive, that your joy may be full.”",
        "mv_citation": "John 16:24, NKJV",
        "prayer": "Father, thank You that through Christ I can come to You boldly at any hour. In Jesus’ name. Amen."
    },
    {
        "day": 16,
        "title": "The Hope of Glory",
        "opening": "“Christ in you, the hope of glory.” (Colossians 1:27, NKJV)",
        "body": [
            "Yesterday, we saw that the Sacrifice of the Lord Jesus opened the door to God for us, so that we can pray and be assured that He hears us. We can continue in that line of thought and find that we have Someone on our side in the Throne Room, and that this Someone has also prepared seats for us in that very Room.",
            "The Bible refers to this provision as the ‘hope of glory’. It means that now, today, we can be assured that if we have submitted to God through faith in Christ for salvation, we are guaranteed a place with God in the age to come. Yes, in Christ Jesus, our future is secure because our future is in Christ.",
            "This is something to rejoice in. After all, death is something we all fear, doubtful of what comes after. But we have this assurance from God: glory awaits us who are in Christ. Therefore, in this area too, we ought to give thanks to the One who makes all this possible: God."
        ],
        "mv_text": "“Through whom also we have access by faith into this grace in which we stand, and rejoice in hope of the glory of God.”",
        "mv_citation": "Romans 5:2, NKJV",
        "prayer": "Lord, thank You for the hope of glory. Because Christ is in me, I rejoice in the future You have secured. Amen."
    },
    {
        "day": 17,
        "title": "The Gift of Life and Breath",
        "opening": "“And He is not served by human hands, as if He needed anything. Rather, He Himself gives everyone life and breath and everything else.” (Acts 17:25, CSB)",
        "body": [
            "In the creation story, we are given insight into how humans came to be. God formed man out of the dust of the earth and poured His breath into that creation. It was after this action that the man became a living being.",
            "There is no doubt that without breath, the result would be death. This reaches beyond the act of breathing itself: every human person requires breath to remain alive, even those on life support. It is for this gift that we thank God. For the healthy, what is needed is available, and for the sick too.",
            "Even the plants we eat are beneficiaries of this breath of life. The originator and giver of this gift is the Lord Almighty. God designed us in this manner and makes provision for our sustenance in accordance with our design."
        ],
        "mv_text": "“The Spirit of God has made me, and the breath of the Almighty gives me life.”",
        "mv_citation": "Job 33:4, NKJV",
        "prayer": "My Maker, I thank You for giving me life and for sustaining it. Your wisdom and power know no bounds. Amen."
    },
    {
        "day": 18,
        "title": "The Gift of Health",
        "opening": "“Bless the Lord, O my soul, and forget not all His benefits: who forgives all your iniquities, who heals all your diseases.” (Psalm 103:2–3, NKJV)",
        "body": [
            "Every day, our health is given to us by God.",
            "Think about it: you did not heal yourself when you slept last night. You did not tell your heart to keep beating, or your blood to keep flowing, or your body to fight off sickness. God did that for you while you were sleeping.",
            "David said, “Forget not all His benefits” (Psalm 103:2). One of those benefits is healing. We are quick to remember what God has not done, and we forget what He does for us every day.",
            "And 3 John 2 tells us something beautiful: God wants you healthy. It is His wish. It is His desire. Your health shows His power, and it also shows His heart for you.",
            "Dear believer in Christ Jesus, be reminded that health is among the by-products of salvation.",
            "He died for that too."
        ],
        "mv_text": "“Beloved, I pray that you may prosper in all things and be in health, just as your soul prospers.”",
        "mv_citation": "3 John 2, NKJV",
        "prayer": "Father, thank You for the health You give me each day. Keep me in Your care. Amen."
    },
    {
        "day": 19,
        "title": "Daily Bread",
        "opening": "“Give us this day our daily bread.” (Matthew 6:11, NKJV)",
        "body": [
            "Jesus taught us to pray, “Give us this day our daily bread.” Bread for the whole year is not on the list. God wants to provide for you one day at a time.",
            "You may not know how tomorrow’s rent will be paid. You may not know where next week’s food will come from. But look at today: God has given you today. He has fed you today. He has kept you today.",
            "Every meal you eat is a love letter from God. It is Him saying, “I see you. I have not forgotten you. I care for you.”",
            "When the Israelites were in the wilderness, God gave them manna every morning (Exodus 16). If they tried to store it for tomorrow, it would spoil, because God wanted them to learn to trust Him daily. He is still the same God.",
            "He opens His hand and satisfies every living thing, leaving no one out. If He feeds the birds that do not have a job, a shop, or a salary, how much more will He feed you, His child?",
            "Live every day depending totally on the Lord. Your Father knows what you need, and He never misses a day."
        ],
        "mv_text": "“The eyes of all look expectantly to You, and You give them their food in due season. You open Your hand and satisfy the desire of every living thing.”",
        "mv_citation": "Psalm 145:15–16, NKJV",
        "prayer": "Father, thank You for my daily bread and every provision. I trust You today, and I will trust You again tomorrow. Amen."
    },
    {
        "day": 20,
        "title": "Strength to Work",
        "opening": "“And you shall remember the Lord your God, for it is He who gives you power to get wealth.” (Deuteronomy 8:18, NKJV)",
        "body": [
            "God has blessed us with many gifts that we see and appreciate only when we slow down and think. It is God who gave us life, the ability to think, move, learn, create, make decisions, and go about our business. Work and the strength to work all come from God; they are His gifts. Therefore, we have every reason to give thanks to God for both.",
            "In Deuteronomy 8:17–18, we see Moses telling the Israelites to give God the credit for the prosperity of the work of their hands. The truth of this statement was confirmed by Paul when he said that he planted and Apollos watered, and that it is God who causes the growth (1 Corinthians 3:6). Even as God requires us to work, we should always bear in mind that the strength and the wisdom to do the work are given to us by God, and that whatever prosperity we receive from our work comes from Him.",
            "Bonus point: God will only prosper a work that is done sincerely and diligently (Colossians 3:23–24).",
            "Let us cultivate an attitude of thanksgiving. Let us always thank the Lord for the strength and the ability to work. And let us always remember that every increase we receive as a result of our work comes from the Lord."
        ],
        "mv_text": "“And whatever you do, do it heartily, as to the Lord and not to men.”",
        "mv_citation": "Colossians 3:23, NKJV",
        "prayer": "Lord, thank You for the strength to work and for the work itself. Help me to labour diligently and to give You glory for every increase. Amen."
    },
    {
        "day": 21,
        "title": "Family and Home",
        "opening": "“God sets the solitary in families; He brings out those who are bound into prosperity.” (Psalm 68:6, NKJV)",
        "body": [
            "Nothing can exist without a progenitor. Everything we know on this earth began from something or somewhere, and the family is something God started Himself because He had a plan and a goal. Just as an architect does not build without a plan, God does not do things without one.",
            "When God decided to place you in the family you found yourself in, it was an intentional act. He placed you there with purpose, because His plans for your life and your family’s can be fulfilled only with you there (Jeremiah 1:5).",
            "Since God is the designer of everything, we can look at Him much like an artist whose work of art is the family. When we admire an artist’s work, we see the beauty and the effort put into it, and so we appreciate it. We treat it with care because we do not want to damage it.",
            "In the same way, thanking God for the gift of family cannot stop at verbal confessions of prayer. True gratitude is shown also in our actions, as when we honour what the Lord designed and abide by the rules He set in place beforehand."
        ],
        "mv_text": "“Behold, children are a heritage from the Lord, the fruit of the womb is a reward.”",
        "mv_citation": "Psalm 127:3, NKJV",
        "prayer": "Father, thank You for placing me in my family with purpose. Help me to honour what You have designed. In Jesus’ name. Amen."
    },
    {
        "day": 22,
        "title": "The Brethren",
        "opening": "“I thank my God upon every remembrance of you, always in every prayer of mine making request for you all with joy, for your fellowship in the gospel from the first day until now.” (Philippians 1:3–5, NKJV)",
        "body": [
            "The church is like the human body. Just as the body has many parts, so the church is made up of many parts, and these parts are persons, brothers and sisters whom God is bringing together to make a big family. The brethren are meant to function and work properly so that the whole body may be sound (1 Corinthians 12:12–18).",
            "The Bible tells us that the work of every believer has to be based on faith in the Lord Jesus (Romans 1:17). In Paul’s letters to the Philippians and the Thessalonians (Philippians 1:3–5; 1 Thessalonians 1:2–3), we see him giving thanks to God for these churches. Their faith in the Lord had moved them to help him in the work of the Gospel, and the testimonies of their faith through their works encouraged his own faith.",
            "We’ve all heard testimonies about someone who was very sick, someone doctors might have even given up on. There’s one that comes to mind. In the case of this person, it was a brother in the faith that visited him, encouraged him, and prayed for him. And, by God’s mighty but invisible hands, the man began to get well until he was completely healed.",
            "This testimony has encouraged me to believe more in the greatness and power of God whenever doubt and circumstances want to overshadow me. It has also let me see the power of life that God has deposited in the brethren, the Church.",
            "One thing I want you to remember from today’s devotional is this: when we live by our faith in the Lord Jesus, others get encouraged, and as a result, prayers of thanksgiving will be offered to God on our behalf."
        ],
        "mv_text": "“Now you are the body of Christ, and members individually.”",
        "mv_citation": "1 Corinthians 12:27, NKJV",
        "prayer": "Lord, thank You for my brothers and sisters in Christ. Let my faith encourage them as theirs encourages me. Amen."
    },
    {
        "day": 23,
        "title": "Leaders and Nation",
        "opening": "“Therefore I exhort first of all that supplications, prayers, intercessions, and giving of thanks be made for all men, for kings and all who are in authority, that we may lead a quiet and peaceable life in all godliness and reverence.” (1 Timothy 2:1–2, NKJV)",
        "body": [
            "One of the most incredible and fascinating declarations in the Bible is in Acts 17, from verse 22 through 31: the apostle Paul’s address at the Areopagus. In verse 26, the good apostle declares that from one man, God has “made every nationality to live over the whole earth and has determined their appointed times and the boundaries of where they live” (CSB).",
            "This is one of the strongest and clearest pieces of evidence we have of God’s hand of predetermination as regards our nationality. Put differently, in this declaration we find that none of us was mistakenly born in one nation, region, tribe, or even family. Everything fits as God wanted it to fit, including who our parents would be.",
            "Knowing this, we can approach God in matters of leadership and nation-building with humility, thanksgiving, and petition. 1 Timothy 2:1–2 says as much, as does Jeremiah 29:7. Grumbling should never be the tone with which we mention our leaders and nations to God.",
            "So today, let us thank God for giving us national identities. At the End of Days, we can all legitimately shake hands with someone else and say, “God called me out of this tribe and this nation, unto Himself.” Let us also thank Him for leaders present and forthcoming, then entrust them into His hands."
        ],
        "mv_text": "“And seek the peace of the city where I have caused you to be carried away captive, and pray to the Lord for it; for in its peace you will have peace.”",
        "mv_citation": "Jeremiah 29:7, NKJV",
        "prayer": "Father, thank You for my nation and for our leaders. Help us to pray for them with humility and thanksgiving. Amen."
    },
    {
        "day": 24,
        "title": "When Prayers Are Answered",
        "opening": "“I love the Lord, because He has heard my voice and my supplications. Because He has inclined His ear to me, therefore I will call upon Him as long as I live.” (Psalm 116:1–2, NKJV)",
        "body": [
            "When prayers are answered, they sends us back to God with thanks. Answered prayers remind us that God hears. God is not far. He hears the cry of His child.",
            "Think of Hannah. She prayed for a child for years, year after year, and she never stopped praying. One day, God answered and gave her a child. Hannah did not stop there. She took the answer back to God in thanksgiving, with no forgetting and no excuses (1 Samuel 1:26–28).",
            "Think of the ten lepers in Luke 17:11–19. All ten were healed, but only one returned to give thanks, and Jesus said to him, “Your faith has made you well” (NKJV). That is the true mark of answered prayer: thanksgiving to God. Answered prayer sends us back to God with thanks.",
            "Many people pray hard when they are in need, but when God answers, they disappear. They used God to get the blessing and never returned to give Him the glory.",
            "If God has answered you, go back to Him with thanks. Always go back with thanksgiving to God. Your answered prayer opens the way to thanksgiving, and your relationship with God continues beyond it. It is proof that the God who heard you yesterday will hear you tomorrow."
        ],
        "mv_text": "“I will offer to You the sacrifice of thanksgiving, and will call upon the name of the Lord.”",
        "mv_citation": "Psalm 116:17, NKJV",
        "prayer": "Lord, thank You for hearing and answering me. Help me always to come back to You with thanks. Amen."
    },
    {
        "day": 25,
        "title": "When Prayers Go Unanswered",
        "opening": "“My grace is sufficient for you, for My strength is made perfect in weakness.” (2 Corinthians 12:9, NKJV)",
        "body": [
            "When prayers go unanswered, sometimes God’s answer is grace, and we thank Him for it, even if it is different from what we asked. An unanswered prayer has still been heard. We have assurance in His word that whenever we call on His name, He hears us, and for that we give thanks to Him.",
            "Sometimes God leaves the situation as it is and changes you within it. Paul kept his thorn and received grace to carry it (2 Corinthians 12:6–9). Sometimes He leaves the weakness in place, and His strength is made perfect in it.",
            "Even when our prayers are not answered the way we want, God’s grace is sufficient. Even in our difficult season, His strength is made perfect in our weakness.",
            "If God always said yes to everything we asked for, we would never know our own hearts, and so we would never grow, learn to trust Him, or to depend on His grace. So when God says, “My grace is sufficient,” He is saying, “You may not get what you asked for, but you will have Me. I will give you strength to stand. I will give you peace to endure. I will give you grace to keep going.”",
            "By His grace, the very things that should make us quit, give in to depression, or give up keep us going and give us unexplainable joy. Why? God’s ways are higher than our ways, and His thoughts are higher than our thoughts (Isaiah 55:8–9). He also gives us the grace to go through these things and come out stronger and sturdier. For this we should always give thanks to Him",
            "So we should always rejoice, even when our prayers go unanswered. We have a God who knows what is best for us, and that is our reason to rejoice. God’s grace is sufficient."
        ],
        "mv_text": "“For as the heavens are higher than the earth, so are My ways higher than your ways, and My thoughts than your thoughts.”",
        "mv_citation": "Isaiah 55:9, NKJV",
        "prayer": "Lord, thank You that You hear me even when the answer differs from what I asked. Let Your grace be enough for me. Amen."
    },
    {
        "day": 26,
        "title": "Midnight Songs",
        "opening": "“But at midnight Paul and Silas were praying and singing hymns to God, and the prisoners were listening to them.” (Acts 16:25, NKJV)",
        "body": [
            "Thanksgiving can rise in the dark, before anything changes. Praise offered in the darkest place can turn into a great miracle.",
            "Paul and Silas prayed in the darkest prison, wounded and in pain. In those days, with no electricity, that prison would have been dark. Maybe it was cold or hot, but it was certainly an uncomfortable place.",
            "Still, in such a place, they praised. They sang songs, despite having no instruments to make melodious beats, no lighting, no stage, and no microphone. Chained, they praised God. Wounded, they praised God.",
            "Many people in that situation would complain, crying and asking, “God, why me? God, where are You?” Paul and Silas did the opposite. At midnight, the darkest hour, they chose to pray and sing. Even in that situation, they judged God faithful and praised Him. And God broke the chains and freed them from bondage.",
            "Thanksgiving is necessary in every situation. Wounded, beaten, whatever our situation, we should thank God. God changes situations, as we see from the fact that He eventually broke their chains.",
            "Moreover, when God broke the chains, Paul and Silas stayed where they were and did not run away in fear. They preached, and the jailer and his whole family were saved that same night. In every situation, before you act and after you take a decision or step, always give praise to God."
        ],
        "mv_text": "“The Lord will command His lovingkindness in the daytime, and in the night His song shall be with me.”",
        "mv_citation": "Psalm 42:8, NKJV",
        "prayer": "Lord, give me a heart that praises You at midnight, before anything changes. Amen."
    },
    {
        "day": 27,
        "title": "When the Fig Tree Fails",
        "opening": "“Yet I will rejoice in the Lord, I will joy in the God of my salvation.” (Habakkuk 3:18, NKJV)",
        "body": [
            "When the fig tree fails, everything around us may fail, and we can still rejoice in God.",
            "The Lord wants us to live in consistent joy: in every season, even in trials, even when we fail, our joy is everlasting.",
            "Imagine a farmer who wakes up in the morning full of hope. He walks to his farm, but there is nothing to harvest. The fig tree that used to give him fruit is dry. The vines are empty. The olive tree has failed. The field that used to be green is now empty and barren. The sheep are gone from the fold. The cattle are gone from the stalls. Everything he depended on has failed, perhaps for the whole year. And yet he says, “I will rejoice in the Lord.”",
            "This joy is a choice. The Scripture says, “Yet I will rejoice.” We must choose to rejoice every day, in every situation and every circumstance. That is the kind of joy God wants us to live in: a consistent joy that holds steady through changing circumstances, whether or not the bank account is full, the job is secure, and the relationship is sweet. A joy that persists, even with trials in view. A joy that persists, even with disappointment in sight.",
            "No matter what is happening around us, joy is a decision that comes from the Person living inside us. The joy of the Lord is our strength, and our strength comes from within. Rejoice in the Lord always; again I say, rejoice!"
        ],
        "mv_text": "“Do not sorrow, for the joy of the Lord is your strength.”",
        "mv_citation": "Nehemiah 8:10, NKJV",
        "prayer": "Lord, though everything around me fails, I choose to rejoice in You. Be my strength. Amen."
    },
    {
        "day": 28,
        "title": "Thankful for the Trials",
        "opening": "“Dear brothers and sisters, when troubles of any kind come your way, consider it an opportunity for great joy. For you know that when your faith is tested, your endurance has a chance to grow.” (James 1:2–3, NLT)",
        "body": [
            "“See trials as a reason to rejoice” is a strange thing to say to someone. Yet when the apostle James wrote it to the brethren, he meant well. His purpose was to help us see that with every trial we face, God is granting us opportunities to be refined, toughened up, and improved. He says exactly this in the verses that follow.",
            "What if someone like Joseph had not faced the trial of his brothers’ wickedness or the temptation of Potiphar’s wife? He might have lived a normal life, though certainly never an extraordinary one. The same can be said of his father Jacob, and of Moses, David, every prophet of the Old Testament, and every apostle of the New.",
            "The apostle Paul certainly knew what he was talking about when he declared in 1 Corinthians 8:1 that knowledge makes a person conceited. We dare to argue that conceit finds little room in someone who knows that a single trial can knock them off their high horse. Maybe Samson would have fared better if he had encountered enough trials and contemplated the state of his soul.",
            "We thank God that He has enabled us to see things clearly, including the blessedness of trials. And we thank Him for the grace to contemplate them, to overcome them, and to grow when we overcome them."
        ],
        "mv_text": "“We can rejoice, too, when we run into problems and trials, for we know that they help us develop endurance. And endurance develops strength of character, and character strengthens our confident hope of salvation.”",
        "mv_citation": "Romans 5:3–4, NLT",
        "prayer": "Lord, thank You for every trial that refines me. Give me grace to endure and to grow. Amen."
    },
    {
        "day": 29,
        "title": "The Sacrifice of Thanksgiving",
        "opening": "“Therefore by Him let us continually offer the sacrifice of praise to God, that is, the fruit of our lips, giving thanks to His name.” (Hebrews 13:15, NKJV)",
        "body": [
            "One of the most marvellous differences between the Old Testament and the New is the matter of sacrifice. Under the Law of Moses, sacrifices were very literal: a scapegoat was a real goat, and a black sheep was a literal sheep. Yet sacrifices were largely an expression of gratitude: gratitude for the provision, protection, forgiveness, and all-round presence of God.",
            "In the New Testament, because of the provision of the blood of Christ Jesus, things are slightly different. We are still very grateful, yes, and we still offer sacrifices, certainly. However, we express our gratitude to God through what the Bible calls the ‘fruit of our lips,’ meaning heartfelt words (Hebrews 13:15).",
            "Speaking words of thanks, even muttering them, pleases God greatly. Derek Prince said that this is something we must make a habit. According to him, he became so sensitive to speaking words of thanks to God that he found himself unable to grumble about anything, however big or small.",
            "Let us also make it a habit to thank God for everything and anything, any time and every time. One, it keeps us conscious of His presence in our lives. Two, it pleases Him greatly, even more than offerings of bulls and bundles."
        ],
        "mv_text": "“Offer to God thanksgiving, and pay your vows to the Most High.”",
        "mv_citation": "Psalm 50:14, NKJV",
        "prayer": "Lord, receive the sacrifice of thanksgiving from my lips today. Teach me to thank You at all times. Amen."
    },
    {
        "day": 30,
        "title": "Thus Far the Lord Has Helped Us",
        "opening": "“Thus far the Lord has helped us.” (1 Samuel 7:12, NKJV)",
        "body": [
            "The human memory is amazing. God has engineered our minds in such a way that we can forget things (which we often complain about). Yet it is because we can forget that we are not perpetually traumatised by incidents of the past, such as injuries, pain, grief, and so much else.",
            "Still, there is a part of us that needs to deliberately call things to mind. This is the part that helps us remain grateful to God for great things like the Cross of Christ and our new identity as Spirit-born members of His household, and also for living through 2026 (one day to go!) with hope and with God in this world.",
            "Truly, we can declare with the prophet Samuel that God helped us cover the distance we have come (1 Samuel 7:12). And for the distances we are yet to cover, God is still very present to help us walk through them and come out glorious.",
            "So if you could not meet your goals this year, thank God. And if you happened to match every expectation, thank God still. The God who helped us scale mountains this year is already present in 2027. Therefore, let us be thankful and confident that come 2027, the Lord God will still lead, restore, guide, comfort, and anoint us, to the glory of His name."
        ],
        "mv_text": "“I will remember the works of the Lord; surely I will remember Your wonders of old.”",
        "mv_citation": "Psalm 77:11, NKJV",
        "prayer": "Lord, thank You that thus far You have helped me. I trust You to lead me through the year ahead. Amen."
    },
    {
        "day": 31,
        "title": "Entering the New Year with Gratitude",
        "opening": "“You crown the year with Your goodness, and Your paths drip with abundance.” (Psalm 65:11, NKJV)",
        "body": [
            "To the glory of God, today is the last day of 2026. What a year it has been!",
            "This year, there were the usual scares and doomsday announcements about the slow or sudden destruction of Earth or its eight-plus billion inhabitants. There were also genuine global causes for concern, from natural issues like extreme heatwaves to anthropogenic ones like potential nuclear conflict. Not to mention artificial intelligence (AI) and all the hysteria around it taking over mankind. This was all in 2026.",
            "Yet God has been faithful. He truly crowned the year with His goodness and made our paths drip with abundance. He led us to make progress in the pursuit of His divine will, and He gave us the satisfaction of having pleased Him.",
            "Therefore, in looking forward to the new year, we must keep close to our hearts His wisdom and power, goodness and lovingkindness, promises and expectations. We must look forward to the coming year with the vigour of those who were once hopeless and helpless but now have God as their Father.",
            "This coming year, let us trust God for great things in His name: to conceive them and to do them. Let us press more passionately and more discerningly into the upward calling: to be like Christ Jesus in speech, conduct, love, faith, and purity.",
            "May the same Lord and Father of all, who kept us through 2026, keep us through 2027, and lead us to work in righteousness and by the Holy Spirit, for His glory alone. Amen!"
        ],
        "mv_text": "“I press toward the goal for the prize of the upward call of God in Christ Jesus.”",
        "mv_citation": "Philippians 3:14, NKJV",
        "prayer": "Father, thank You for crowning this year with Your goodness. Lead me into the new year with gratitude and trust. Amen."
    }
]

script_dir = os.path.dirname(os.path.abspath(__file__))

# Read shared master template from the root project folder (parent of 2026December)
template_path = os.path.normpath(os.path.join(script_dir, "..", "devotional-template.html"))
if not os.path.exists(template_path):
    print(f"Error: Template file '{template_path}' not found.")
    exit(1)

with open(template_path, "r", encoding="utf-8") as f:
    template_content = f.read()

# Output to the folder containing this script (2026December)
output_dir = script_dir
total_days = len(december_devotionals)

# Generate individual HTML files
for entry in december_devotionals:
    day = entry["day"]
    title = entry["title"]

    # Body HTML paragraph construction (with HTML escaping so &, <, > don't break markup)
    body_html = "\n".join([f"<p>{html.escape(p, quote=False)}</p>" for p in entry["body"]])

    # Navigation links: Day 1 bridges to November 30; Day 31 stops at '#'
    prev_link = "../2026November/day30.html" if day == 1 else f"day{day - 1}.html"
    next_link = f"day{day + 1}.html" if day < total_days else "#"

    # Client-side date guard script for December 2026 (month index 11, Africa/Lagos)
    date_guard_script = f"""<script>
  (function() {{
    const parts = new Intl.DateTimeFormat('en-CA', {{
      timeZone: 'Africa/Lagos',
      year: 'numeric',
      month: '2-digit',
      day: '2-digit'
    }}).format(new Date()).split('-');

    const currentYear = Number(parts[0]);
    const currentMonth = Number(parts[1]) - 1; // 11 = December
    const currentDay = Number(parts[2]);

    const pageYear = 2026;
    const pageMonth = 11;
    const pageDay = {day};

    if (
      currentYear < pageYear ||
      (currentYear === pageYear && currentMonth < pageMonth) ||
      (currentYear === pageYear && currentMonth === pageMonth && currentDay < pageDay)
    ) {{
      alert("This devotional is not available yet. It will unlock on December {day}. Redirecting to today's reading.");
      window.location.href = "../index.html";
    }}
  }})();
</script>"""

    # Inject the date guard directly before </head>
    page_html = template_content.replace("</head>", f"{date_guard_script}\n</head>", 1)

    # Replace template placeholders
    page_html = page_html.replace("{{MONTH}}", "December")
    page_html = page_html.replace("{{MONTH_UPPER}}", "DECEMBER")
    page_html = page_html.replace("{{DAY}}", str(day))
    page_html = page_html.replace("{{TITLE}}", html.escape(title, quote=True))
    page_html = page_html.replace("{{OPENING}}", html.escape(entry["opening"], quote=False))
    page_html = page_html.replace("{{BODY}}", body_html)
    page_html = page_html.replace("{{MEM_VERSE}}", html.escape(entry["mv_text"], quote=True))
    page_html = page_html.replace("{{MEM_REF}}", html.escape(entry["mv_citation"], quote=True))
    page_html = page_html.replace("{{PRAYER}}", html.escape(entry["prayer"], quote=False))
    page_html = page_html.replace("{{PREV_LINK}}", prev_link)
    page_html = page_html.replace("{{NEXT_LINK}}", next_link)

    file_name = f"day{day}.html"
    file_path = os.path.join(output_dir, file_name)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(page_html)

print(f"Successfully generated all {total_days} guarded HTML pages in '{output_dir}'.")
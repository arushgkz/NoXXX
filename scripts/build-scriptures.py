#!/usr/bin/env python3
"""
Builds app/src/main/assets/scriptures.json: the Bhagavad Gita verses (in English)
that NoXXX shows each day, on block screens, and in the urge-help screen.

Run from anywhere:

    python3 scripts/build-scriptures.py

Each entry gets a link that opens the verse on holy-bhagavad-gita.org.
"""
import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "app" / "src" / "main" / "assets" / "scriptures.json"

# (chapter, verse, text, shown when something is blocked or when struggling)
# Themes: self-mastery, overcoming desire/anger/delusion, steadiness of mind,
# discipline, hope, dharma, peace, and devotion.
VERSES = [
    # Chapter 2: Sankhya Yoga — Equanimity & Mastery of the Senses
    (2, 3, "Yield not to weakness, O Arjuna; it does not befit you. Cast off this petty faint-heartedness and arise, O scorcher of foes.", True),
    (2, 14, "The contacts of the senses with their objects bring heat and cold, pleasure and pain. They come and go and are impermanent; endure them bravely.", True),
    (2, 15, "The steady person whom pain and pleasure cannot disturb, who remains the same in both, is indeed fit for immortality.", True),
    (2, 38, "Treating alike pleasure and pain, gain and loss, victory and defeat, engage yourself in your duty; thus you shall incur no sin.", False),
    (2, 47, "You have a right to action alone, never to its fruits. Let not the fruits of action be your motive, nor let your attachment be to inaction.", False),
    (2, 48, "Perform your actions steadfast in yoga, abandoning attachment, and remaining balanced in success and failure. Evenness of mind is called yoga.", False),
    (2, 50, "One endowed with wisdom leaves behind both good and evil deeds here. Therefore strive for yoga; yoga is skill in action.", False),
    (2, 55, "When one casts off all the desires of the mind and is satisfied in the Self by the Self alone, then one is said to be of steady wisdom.", True),
    (2, 56, "One whose mind is unshaken in sorrow, who is free from craving for pleasure, and from whom attachment, fear, and anger have departed, is a sage of steady wisdom.", True),
    (2, 58, "When a person withdraws the senses from sense objects on all sides, as a tortoise draws in its limbs, that person's wisdom is firmly established.", True),
    (2, 60, "The turbulent senses forcibly carry away the mind even of a wise person who is striving for self-control.", True),
    (2, 61, "Restraining all the senses, one should sit steadfast, intent on Me; for one whose senses are under control possesses steady wisdom.", True),
    (2, 62, "Dwelling on the objects of the senses creates attachment to them; from attachment springs desire, and from unfulfilled desire arises anger.", True),
    (2, 63, "From anger comes delusion; from delusion, loss of memory; from loss of memory, the ruin of reason; and when reason is ruined, one falls.", True),
    (2, 64, "But the self-controlled person, moving among sense objects with senses free from attraction and aversion, attains tranquility.", True),
    (2, 65, "In that tranquility all sorrows come to an end; for the intellect of the tranquil-minded soon becomes firmly steady.", False),
    (2, 67, "As the wind sweeps away a ship upon the waters, even a single wandering sense carries away a person's discrimination.", True),
    (2, 68, "Therefore, O mighty-armed Arjuna, one whose senses are completely restrained from their objects has wisdom firmly established.", True),
    (2, 70, "As the waters enter the ocean, which is filled yet remains unmoved, so one whom all desires enter without disturbing attains peace—not the seeker of desires.", True),
    (2, 71, "That person attains peace who gives up all desires and moves about free from longing, free from the sense of 'mine,' and free from ego.", True),

    # Chapter 3: Karma Yoga — Selfless Action & Overcoming Desire
    (3, 8, "Perform your bounden duty, for action is superior to inaction. Even the maintenance of your body would not be possible without action.", False),
    (3, 19, "Therefore, without attachment, constantly perform the work that should be done; for by acting without attachment, one attains the Supreme.", False),
    (3, 30, "Dedicating all actions to Me, with your mind centered on the Self, free from expectation and selfishness, act without mental distress.", False),
    (3, 34, "Attraction and aversion dwell in the objects of every sense. Do not come under their sway, for they are the two foes on the path.", True),
    (3, 35, "Better is one's own duty, though imperfectly performed, than the duty of another well performed.", False),
    (3, 37, "It is desire, it is anger, born of the quality of passion, all-consuming and greatly sinful; know this to be the enemy here.", True),
    (3, 39, "Wisdom is enveloped by this constant enemy of the wise in the form of desire, which is insatiable like fire.", True),
    (3, 40, "The senses, the mind, and the intellect are said to be the seat of desire. Through these it clouds wisdom and deludes the embodied soul.", True),
    (3, 41, "Therefore, O best of the Bharatas, control the senses from the very beginning and slay this sinful destroyer of knowledge and realization.", True),
    (3, 43, "Thus knowing Him who is superior to the intellect, and steadying the self by the Self, conquer this formidable enemy in the form of desire.", True),

    # Chapter 4: Jnana Karma Sanyasa Yoga — Wisdom & Purification
    (4, 10, "Freed from attachment, fear, and anger, absorbed in Me and taking refuge in Me, many purified by the austerity of wisdom have attained My being.", False),
    (4, 11, "In whatever way people approach Me, even so do I welcome and reward them; everyone follows My path in all respects.", False),
    (4, 36, "Even if you were the most sinful of all sinners, you shall cross over all wrong by the raft of knowledge alone.", False),
    (4, 38, "Indeed, there is nothing in this world so purifying as true knowledge. One perfected in yoga finds this in due time within oneself.", False),
    (4, 39, "One who is full of faith, devoted to knowledge, and has mastered the senses attains wisdom, and having attained it, quickly reaches supreme peace.", False),
    (4, 42, "Therefore, with the sword of wisdom, cut apart the doubt born of ignorance that lingers in your heart. Take refuge in yoga and arise.", True),

    # Chapter 5: Karma Sanyasa Yoga — Detachment & Inner Joy
    (5, 10, "One who acts without attachment, offering all actions to the Divine, is untouched by sin, just as a lotus leaf is untouched by water.", False),
    (5, 21, "With the mind unattached to external pleasures, one finds happiness within the Self; united with the Divine in meditation, one attains imperishable joy.", True),
    (5, 22, "The pleasures born of sense contact are only sources of sorrow; they have a beginning and an end. The wise do not delight in them.", True),
    (5, 23, "One who is able to withstand the force of desire and anger here in this very life, before leaving the body, is steadfast and truly happy.", True),

    # Chapter 6: Dhyana Yoga — Mastering the Mind
    (6, 5, "Let a person lift the self by the Self, and never let the self be degraded. For the Self alone is one's friend, and the self alone is one's enemy.", True),
    (6, 6, "For one who has conquered the mind, the mind is the best of friends; for one who has failed to do so, the mind acts as the greatest enemy.", True),
    (6, 17, "For one who is moderate in eating and recreation, balanced in effort, and regulated in sleep and waking, yoga destroys all sorrow.", False),
    (6, 19, "As a lamp in a windless place does not flicker—such is the simile for the yogi of controlled mind practicing union with the Self.", False),
    (6, 26, "Wherever the restless and unsteady mind wanders away, restrain it from there and bring it back under the control of the Self.", True),
    (6, 34, "The mind is truly restless, turbulent, powerful, and stubborn. To control it seems as difficult as controlling the wind.", True),
    (6, 35, "Without doubt, the mind is restless and hard to restrain; yet through steady practice and detachment, it can be mastered.", True),
    (6, 40, "Neither in this world nor in the next is there ruin for one who strives for good. No one who does good ever comes to an evil end.", False),

    # Chapters 7 & 8: Knowledge, Devotion & Remembrance
    (7, 14, "This divine illusion of Mine is difficult to overcome; yet those who take refuge in Me alone cross beyond it.", True),
    (8, 7, "Therefore, remember Me at all times and carry out your duty. With your mind and intellect fixed on Me, you shall surely come to Me.", False),
    (8, 14, "To one who constantly remembers Me with an undivided mind, I am easily attained, for such a yogi is ever steadfast.", False),

    # Chapter 9: Royal Knowledge & Grace
    (9, 22, "For those who meditate on Me with undivided devotion, ever steadfast, I preserve what they have and provide what they lack.", False),
    (9, 26, "Whoever offers Me with devotion a leaf, a flower, a fruit, or water—that offering of love from a pure heart I gladly accept.", False),
    (9, 27, "Whatever you do, whatever you eat, whatever you offer, whatever you give away, whatever austerity you practice—do it all as an offering to Me.", False),
    (9, 30, "Even if one of very wayward conduct turns to Me with undivided devotion, that person should be regarded as righteous, for the resolve is right.", False),
    (9, 31, "Swiftly that soul becomes righteous and attains lasting peace. Know for certain, Arjuna, that My devotee never perishes.", False),

    # Chapters 10 & 11: Inner Light & Courage
    (10, 10, "To those who are ever steadfast and worship Me with love, I grant the understanding by which they may come to Me.", False),
    (10, 11, "Out of compassion for them, dwelling in their hearts, I dispel the darkness born of ignorance with the shining lamp of wisdom.", False),
    (11, 33, "Therefore arise and win honor; overcome your enemies and enjoy a worthy life. Move forward with firm resolve.", True),

    # Chapter 12: Bhakti Yoga — Peace & Character
    (12, 12, "Better than mechanical practice is knowledge; better than knowledge is meditation; better than meditation is renouncing the fruits of action, for peace immediately follows.", False),
    (12, 13, "One who bears no ill will toward any being, who is friendly and compassionate, free from possessiveness and ego, even-minded in pain and pleasure, and forgiving—that devotee is dear to Me.", False),
    (12, 15, "One by whom the world is not disturbed and who is not disturbed by the world, freed from elation, anger, fear, and anxiety, is dear to Me.", False),

    # Chapters 13 & 16: Self-Knowledge & Guarding the Heart
    (13, 28, "Seeing the same Lord dwelling equally everywhere, one does not injure the Self by the self, and thus reaches the supreme goal.", False),
    (16, 1, "Fearlessness, purity of heart, steadfastness in wisdom, charity, self-control, sacrifice, study, austerity, and uprightness are the marks of a noble nature.", False),
    (16, 2, "Non-violence, truth, freedom from anger, renunciation, peace, gentleness, compassion, freedom from greed, modesty, and steadiness belong to the divine nature.", False),
    (16, 21, "Triple is the gate to ruin and destruction of the self: lust, anger, and greed. Therefore, abandon these three.", True),
    (16, 22, "Freed from these three gates of darkness, one works for the good of the soul and thereby reaches the highest goal.", True),

    # Chapters 17 & 18: Discipline, Determination & Surrender
    (17, 16, "Serenity of mind, gentleness, silence, self-control, and purity of heart—this is called the austerity of the mind.", True),
    (18, 37, "That which seems like poison at first but tastes like nectar in the end—that happiness is born of the clarity of one's own mind.", True),
    (18, 38, "That which arises from contact of the senses with their objects, seeming like nectar at first but turning to poison in the end—that happiness is born of passion.", True),
    (18, 58, "Fixing your mind on Me, by My grace you shall cross over all obstacles.", False),
    (18, 66, "Setting aside all anxious reliance on lesser things, take refuge in Me alone. I shall free you from all wrong—do not grieve.", False),
    (18, 78, "Wherever there is Krishna, the Lord of yoga, and Arjuna, the dedicated archer, there are surely prosperity, victory, well-being, and firm righteousness.", False),
]


def main() -> int:
    out = [
        {
            "ref": f"Bhagavad Gita {chapter}:{verse}",
            "text": text,
            "url": f"https://www.holy-bhagavad-gita.org/chapter/{chapter}/verse/{verse}/",
            "struggle": for_struggle,
        }
        for chapter, verse, text, for_struggle in VERSES
    ]
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(f"wrote {len(out)} passages ({sum(e['struggle'] for e in out)} for hard moments) to {OUT.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

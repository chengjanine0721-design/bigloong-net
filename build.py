# -*- coding: utf-8 -*-
"""Bigloong static site generator - English piano guide & experience blog.
Design language adapted from hoffmanacademy.com (gold + indigo, rounded, friendly).
URL architecture:
  /, /blog/, /blog/{slug}/, /faq/, /faq/{slug}/, /video-tutorial/, /video-tutorial/{slug}/
  /about-us/ (file about/index.html), /contact-us/ (file contact/index.html)
  /tool/free-online-metronome-for-piano/, /privacy/, /terms/, /404.html, /sitemap.xml, /robots.txt
"""
import os
import json
import hashlib
import html

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "bigloong.net"
AUTHOR = "Alice Baker"
EMAIL = "contact@bigloong.net"

def _asset_ver(rel):
    """基于静态文件内容 md5 的版本号，作为 cache-busting 查询参数，避免浏览器/CDN 缓存旧样式。"""
    p = os.path.join(ROOT, rel.lstrip("/"))
    try:
        with open(p, "rb") as fh:
            return hashlib.md5(fh.read()).hexdigest()[:8]
    except OSError:
        return "0"

CSS_VER = _asset_ver("assets/css/style.css")
JS_VER = _asset_ver("assets/js/main.js")
MET_VER = _asset_ver("assets/js/metronome.js")

def img_ver(url):
    """给图片 URL 加基于文件内容的 md5 版本号，换图后 URL 随之改变，彻底绕过浏览器/CDN 缓存。"""
    if not url:
        return url
    site_prefix = "https://" + SITE
    if url.startswith(site_prefix) and url[len(site_prefix):].startswith("/assets/"):
        path = url[len(site_prefix):]
        return site_prefix + path + "?v=" + _asset_ver(path)
    if url.startswith("/assets/"):
        return url + "?v=" + _asset_ver(url)
    return url

# ---------------------------- data ----------------------------

POSTS = [
    {
        "slug": "how-to-tune-a-piano-yourself-basic-guide",
        "cat": "Beginner Guide",
        "title": "How to Tune a Piano Yourself: A Basic Guide",
        "desc": "Learn how to tune a piano yourself with a basic guide to the tools, the note order and the simple steps that keep your piano in tune between professional visits.",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-11-21",
        "read": "9 min read",
        "seo_title": "How to Tune a Piano Yourself: A Basic DIY Guide",
        "full_h1": "How to Tune a Piano Yourself (A Basic DIY Guide)",
        "body_file": "_tune_piano_body.html",
        "image": "/assets/img/how-to-tune-a-piano-yourself-basic-guide/cover.jpg",
        "cover_img": "/assets/img/how-to-tune-a-piano-yourself-basic-guide/cover.jpg",
        "keywords": "how to tune a piano yourself basic guide, how to tune a piano, piano tuning DIY, tune piano at home, piano tuning tools",
        "toc": [
            ("what-tuning-does", "What Tuning Does"),
            ("tools", "The Tools You Need"),
            ("before-you-start", "Before You Start"),
            ("order-of-work", "The Order of Work"),
            ("finding-notes", "Finding the Notes"),
            ("common-mistakes", "Common Mistakes"),
            ("how-often", "How Often to Tune"),
            ("faq", "FAQ"),
            ("conclusion", "Start Slow and Listen"),
        ],
        "faqs": [
            ("Can a beginner really tune a piano at home", "Yes, for a piano that is already close to pitch and has no structural problems. With a basic kit, a chromatic tuner and a careful approach, a beginner can handle routine drift. Save major pitch raises, broken strings and new instruments for a qualified technician."),
            ("How long does it take to tune a piano yourself", "A first full tuning usually takes two to four hours because you are learning the layout and moving slowly. With practice, an experienced amateur can finish a stable piano in about an hour. Rushing is the main cause of mistakes."),
            ("Will tuning my piano myself damage it", "Not if you use the correct lever, raise pitch gently and leave large changes to a professional. The real risks are rounded pins from the wrong tool and broken strings from over-tightening, both of which are avoidable with patience."),
        ],
    },
    {
        "slug": "music-theory-basics-for-piano",
        "cat": "Beginner Guide",
        "title": "Music Theory Basics for Piano",
        "desc": "Learn music theory basics for piano: the notes, scales, intervals, chords and rhythm that make every song easier to understand and play, even if you are teaching yourself at home.",
        "emoji": "\U0001F3B9",
        "c1": "#E7E5F6", "c2": "#FFF0C9",
        "date": "2026-11-21",
        "read": "11 min read",
        "seo_title": "Music Theory Basics for Piano: A Beginner Guide",
        "full_h1": "Music Theory Basics for Piano (A Beginner Friendly Guide)",
        "body_file": "_music_theory_body.html",
        "image": "/assets/img/music-theory-basics-for-piano/cover.jpg",
        "cover_img": "/assets/img/music-theory-basics-for-piano/cover.jpg",
        "keywords": "learning piano by yourself, adult beginner piano, best way to learn piano as an adult, how to learn piano adults, piano lessons beginner adult, music theory basics for piano",
        "toc": [
            ("why-theory", "Why Theory Helps"),
            ("alphabet", "The Musical Alphabet"),
            ("rhythm", "Note Values and Rhythm"),
            ("scales", "Major and Minor Scales"),
            ("intervals", "Intervals"),
            ("chords", "Chords"),
            ("reading", "Reading Music Without Fear"),
            ("practice", "How to Practise Theory"),
            ("faq", "FAQ"),
            ("conclusion", "Theory Is a Tool"),
        ],
        "faqs": [
            ("Do I need theory to play the piano", "No, you can start playing by ear or from chord charts straight away. But theory makes later learning much faster and helps you understand what you are doing. A little knowledge early on saves a lot of guesswork."),
            ("Is it harder to learn piano as an adult", "Adults sometimes find fingering and rhythm slower to settle, but they usually understand theory and practice habits faster than children. With realistic goals and short daily sessions, adult beginners often make swift, steady progress."),
            ("What theory should a complete beginner learn first", "Start with the musical alphabet, the layout of white and black keys, note values, the C major scale and three basic chords. Those few ideas unlock a large amount of beginner music."),
        ],
    },
    {
        "slug": "piano-finger-exercises-for-beginners",
        "cat": "Beginner Guide",
        "title": "Piano Exercises for Beginners",
        "desc": "Build control with simple piano exercises for beginners. Learn finger drills, five-finger patterns, slow scales and a short daily routine that actually sticks.",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-11-22",
        "read": "10 min read",
        "seo_title": "Piano Exercises for Beginners: Simple Daily Drills That Work",
        "full_h1": "Piano Exercises for Beginners (Simple Daily Drills That Work)",
        "body_file": "_piano_exercises_body.html",
        "image": "/assets/img/piano-finger-exercises-for-beginners/cover.jpg",
        "cover_img": "/assets/img/piano-finger-exercises-for-beginners/cover.jpg",
        "keywords": "piano exercises for beginners, piano practice for beginners, piano exercise, piano drills for beginners",
        "toc": [
            ("why-exercises", "Why Exercises Matter"),
            ("before-you-start", "Posture and Hand Shape"),
            ("warm-up", "The Warm-Up"),
            ("five-finger-patterns", "Five-Finger Patterns"),
            ("scales", "Slow Scales"),
            ("finger-independence", "Finger Independence"),
            ("hands-together", "Hands Together"),
            ("rhythm", "Rhythm Variations"),
            ("routine", "A Daily Routine"),
            ("mistakes", "Common Mistakes"),
            ("faq", "FAQ"),
            ("conclusion", "Start Small"),
        ],
        "faqs": [
            ("How long should a beginner practise piano each day", "Ten to twenty minutes of focused daily practice is a great start. Short, regular piano exercises for beginners build technique faster than one long session a week, because the brain consolidates the movement between sessions."),
            ("Do I need a teacher to do these exercises correctly", "No, these drills are safe to do on your own if you stay relaxed and stop when you feel strain. A teacher is still valuable for catching small posture issues early, but a careful self-taught player can make steady progress with them."),
            ("How soon will I see results from finger exercises", "Most beginners notice smoother, more even fingers within two to three weeks of short daily practice. Stronger independence in the weak fingers takes a little longer, so be patient and keep the sessions consistent."),
        ],
    },
    {
        "slug": "how-to-play-chords-on-piano",
        "cat": "Beginner Guide",
        "title": "How to Play Chords on Piano",
        "desc": "Build fuller chords and smoother changes from day one. Learn major and minor triads, fingering, a simple piano chords chart and easy progressions.",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-11-20",
        "read": "11 min read",
        "seo_title": "How to Play Chords on Piano: Beginner Chord Guide & Chart",
        "full_h1": "How to Play Chords on Piano (Beginner Chord Guide & Chart)",
        "body_file": "_chords_body.html",
        "image": "/assets/img/how-to-play-chords-on-piano/cover.jpg",
        "cover_img": "/assets/img/how-to-play-chords-on-piano/cover.jpg",
        "keywords": "how to play chords on piano, how to play piano chords, playing chords on piano, how to play a chord on piano, piano music chords for beginners, piano chords chart, piano chord, piano chord structure, understanding piano chords, chords on piano, chords piano tutorial, study piano chords",
        "toc": [
            ("what-is-a-chord", "What Is a Piano Chord?"),
            ("triads", "Major and Minor Triads"),
            ("chord-chart", "A Simple Chords Chart"),
            ("fingerings", "Smooth Fingerings"),
            ("chord-structure", "Chord Structure"),
            ("progressions", "Simple Progressions"),
            ("chord-changes", "Smooth Chord Changes"),
            ("tutorial", "Step by Step Tutorial"),
            ("faq", "FAQ"),
            ("conclusion", "Start Today"),
        ],
        "faqs": [
            ("What is the easiest chord to start with on piano", "C major is the best first chord. It uses only white keys and fits comfortably under fingers 1 3 5, so you can focus on tone and relaxation rather than awkward positions. From there, A minor and G major are natural next steps."),
            ("How long does it take to play chords smoothly", "Most players can hold a few basic chords within a first week and move between them smoothly after two to four weeks of short daily practice. Consistency matters more than session length."),
            ("Do I need to read music to play chords", "No. Chord charts name the notes or shapes directly, so you can start playing immediately. Reading music is still worth adding later because it opens up far more songs."),
        ],
    },
    {
        "slug": "how-much-does-a-piano-cost",
        "cat": "Buying Guide",
        "title": "How Much Does a Piano Cost in 2026",
        "desc": "A complete price guide by piano type. Compare digital pianos, uprights and grand pianos, brand prices and the hidden costs of ownership.",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-11-19",
        "read": "12 min read",
        "seo_title": "How Much Does a Piano Cost in 2026? Complete Price Guide by Type",
        "full_h1": "How Much Does a Piano Cost in 2026? (Complete Price Guide by Type)",
        "body_file": "_piano_cost_body.html",
        "image": "/assets/img/how-much-does-a-piano-cost/cover.jpg",
        "cover_img": "/assets/img/how-much-does-a-piano-cost/cover.jpg",
        "keywords": "how much does a piano cost, piano price, how much does a new piano cost, average piano cost, how much for a piano, cost of a piano, piano pricing, digital piano cost, upright piano cost, steinway piano cost",
        "toc": [
            ("price-by-type", "Price Ranges by Type"),
            ("digital-pianos", "Digital Pianos and Keyboards"),
            ("upright-pianos", "Acoustic Upright Pianos"),
            ("grand-pianos", "Grand Pianos"),
            ("prices-by-brand", "Prices by Brand"),
            ("choose-by-budget", "Choose by Budget"),
            ("beginners", "Piano Costs for Beginners"),
            ("faq", "FAQ"),
            ("conclusion", "Conclusion"),
        ],
        "faqs": [
            ("What is the 80/20 rule for piano", "The 80/20 rule means roughly 80 percent of your progress comes from 20 percent of your practice. Spend most of your time on the few difficult bars that hold a piece back rather than playing it from the top again and again."),
            ("Does piano lower cortisol", "Playing the piano is an active form of music engagement that several studies link to reduced cortisol, the body's stress hormone. Practising and playing for pleasure can lower stress and improve mood."),
        ],
    },
    {
        "slug": "how-to-start-learning-piano",
        "cat": "Beginner Guide",
        "title": "How to Start Learning Piano as a Beginner",
        "desc": "15 quick tips on how to start learning piano, from choosing your first keyboard and finding middle C to finger technique and a simple daily practice routine.",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#FBE8F2",
        "date": "2026-11-18",
        "read": "18 min read",
        "seo_title": "A Full Guide to Start Learning Piano as a Beginner [15 Quick Tips]",
        "full_h1": "How to Start Learning Piano as a Beginner: 15 Quick Tips (Everything You Need to Know)",
        "body_file": "_piano_article_body.html",
        "image": "/assets/img/how-to-start-learning-piano/cover.jpg",
        "cover_img": "/assets/img/how-to-start-learning-piano/cover.jpg",
        "keywords": "how to start learning piano, learn piano by yourself, piano for beginners, piano tips",
        "toc": [
            ("instrument", "1. Get the Right Instrument"),
            ("hand-position", "Hand and Finger Positioning"),
            ("know-keys", "2. Know the Piano and Keys"),
            ("beginner-songs", "3. Play Beginner Songs"),
            ("how-to-learn", "4. Choose How You Learn"),
            ("finger-exercises", "5. Daily Finger Exercises"),
            ("mistakes", "6. Common Mistakes"),
            ("faq", "FAQ"),
            ("conclusion", "Conclusion"),
        ],
        "faqs": [
            ("How Long Until I Can Play a Song", "It depends on practice frequency, method and song difficulty. A simple melody may come within days or weeks, while a full two hand song takes longer."),
            ("Do I Need to Learn to Read Music", "Not before your first song, but it is highly recommended for long term progress. Start with a few notes and use free tools such as musictheory.net."),
            ("Should a Beginner Get a Piano Teacher", "If you can afford one, a teacher is the most reliable path to good technique. On a budget, self teaching with method books and video lessons works well."),
        ],
    },
    {
        "slug": "how-to-improve-piano-finger-speed-and-dexterity",
        "cat": "Technique",
        "title": "How to Improve Piano Finger Speed and Dexterity",
        "desc": "Relaxed hands, clean technique and a few focused exercises are all it takes to build fast, even fingers. Learn how to improve piano finger speed and dexterity step by step.",
        "emoji": "\U0001F599",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-11-19",
        "read": "9 min read",
        "seo_title": "How to Improve Piano Finger Speed and Dexterity: Exercises That Work",
        "full_h1": "How to Improve Piano Finger Speed and Dexterity (Step by Step)",
        "body_file": "_finger_speed_body.html",
        "image": "/assets/img/how-to-improve-piano-finger-speed-and-dexterity/cover.jpg",
        "cover_img": "/assets/img/how-to-improve-piano-finger-speed-and-dexterity/cover.jpg",
        "keywords": "how to improve piano finger speed and dexterity, finger dexterity exercises piano, play piano faster, piano finger speed test, improve finger speed at home",
        "toc": [
            ("what-is-dexterity", "Speed vs Dexterity"),
            ("relax-first", "Start Relaxed"),
            ("warm-up", "Warm-Up Exercises"),
            ("speed-exercises", "Exercises for Speed"),
            ("at-home-routine", "A Routine at Home"),
            ("measure-progress", "Measure Your Progress"),
            ("common-mistakes", "Common Mistakes"),
            ("faq", "FAQ"),
            ("conclusion", "Conclusion"),
        ],
        "faqs": [
            ("Can adults still build fast fingers", "Yes. Adult learners often progress quickly because they understand the value of slow, deliberate practice. Finger speed is a trained skill, not a talent reserved for children."),
            ("How long does it take to get faster", "Most players notice smoother runs within two to three weeks of short daily practice. Meaningful gains in top speed usually take a few months of consistent work."),
            ("Should I use finger exercises or real music", "Both. Exercises isolate the movement, while real music teaches you to use it. Spend part of each session on technique and the rest on a piece you enjoy."),
        ],
    },
    {
        "slug": "how-to-read-sheet-music-piano",
        "cat": "Beginner Guide",
        "title": "How to Read Sheet Music for Piano",
        "desc": "Learn to read piano sheet music from scratch: the staff, both clefs, note values and a simple method for a new piece. No teacher required.",
        "emoji": "\U0001F3B4",
        "c1": "#E7E5F6", "c2": "#FFF0C9",
        "date": "2026-11-19",
        "read": "11 min read",
        "seo_title": "How to Read Sheet Music for Piano: A Beginner's Guide",
        "full_h1": "How to Read Sheet Music for Piano: A Beginner's Guide",
        "body_file": "_read_sheet_music_body.html",
        "image": "/assets/img/how-to-read-sheet-music-piano/cover.jpg",
        "cover_img": "/assets/img/how-to-read-sheet-music-piano/cover.jpg",
        "keywords": "how to read sheet music piano, how to read piano sheet music for beginners, learn to read piano sheet, how to learn sheet music, learn piano notes",
        "toc": [
            ("the-staff", "The Staff"),
            ("note-values", "Note Values"),
            ("sharps-flats", "Sharps and Flats"),
            ("read-notes", "Reading Notes on the Keyboard"),
            ("a-step-by-step-method", "A Step by Step Method"),
            ("practice-tips", "Tips for Beginners"),
            ("faq", "FAQ"),
            ("conclusion", "Start Reading Today"),
        ],
        "faqs": [
            ("Do I need to read music to play piano", "No, you can learn songs by ear or by following chord charts. But reading opens up far more music and makes learning new pieces much faster, so it is worth adding alongside whatever method you use."),
            ("Which clef should I learn first", "Most beginners start with the treble clef because it carries the melody. Add the bass clef once the treble notes are comfortable. Reading both together comes with practice."),
            ("How long does it take to read sheet music", "You can recognise the basic notes in a couple of weeks of short daily practice. Becoming a fluent, sight reading pianist takes months or years, but the early gains come quickly."),
        ],
    },
    {
        "slug": "do-you-need-88-keys-on-a-piano",
        "cat": "Buying Guide",
        "title": "Do You Need 88 Keys on a Piano?",
        "desc": "A practical guide to keyboard size, from 61 keys to a full 88-key instrument, and which one fits your goals, space and budget as a piano learner.",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-11-23",
        "read": "9 min read",
        "seo_title": "Do You Need 88 Keys on a Piano? 61 vs 76 vs 88 Explained",
        "full_h1": "Do You Need 88 Keys on a Piano? (61 vs 76 vs 88 Keys)",
        "body_file": "_do_you_need_88_body.html",
        "image": "/assets/img/do-you-need-88-keys-on-a-piano/cover.jpg",
        "cover_img": "/assets/img/do-you-need-88-keys-on-a-piano/cover.jpg",
        "keywords": "do you need 88 keys on a piano, do i need 88 keys, 88 keys vs 61 keys, is 61 keys enough, piano keyboard size guide, how many keys do i need",
        "toc": [
            ("what-88-keys-means", "What 88 Keys Give You"),
            ("keyboard-sizes", "61, 76 and 88 Keys Compared"),
            ("weighted-keys", "Weight and Key Action"),
            ("who-needs-88", "Who Should Choose 88 Keys"),
            ("who-can-wait", "Who Can Wait"),
            ("faq", "FAQ"),
            ("conclusion", "The Bottom Line"),
        ],
        "faqs": [
            ("Is 61 keys enough to learn piano", "Yes. For the first one to two years, 61 keys cover beginner pieces, scales, chords and most popular songs. Upgrade to 88 keys only when the music you want to play needs notes outside that range."),
            ("Is an 88 key piano better for beginners", "It is not automatically better, but it is more complete. The extra range and weighted action prepare you for any style of music and avoid an upgrade later. Choose it if your budget and space allow."),
            ("Can I get 88 keys in a portable keyboard", "Yes. Many stage pianos and folding keyboards offer a full 88 key weighted action in a portable package, giving you the full range without needing a permanent space."),
        ],
    },
    {
        "slug": "how-much-do-piano-lessons-cost",
        "cat": "Buying Guide",
        "title": "How Much Do Piano Lessons Cost?",
        "desc": "Understand private and group lesson rates, package deals, and what you really get for your money when budgeting for piano lessons.",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-11-23",
        "read": "11 min read",
        "seo_title": "How Much Do Piano Lessons Cost? 2026 Rates & Price Guide",
        "full_h1": "How Much Do Piano Lessons Cost? (2026 Price Guide)",
        "body_file": "_piano_lessons_cost_body.html",
        "image": "/assets/img/how-much-do-piano-lessons-cost/cover.jpg",
        "cover_img": "/assets/img/how-much-do-piano-lessons-cost/cover.jpg",
        "keywords": "how much are piano lessons, how much do piano lessons cost, average cost of piano lessons, piano lesson rates, piano private lessons rates, how much are piano lessons for kids, fees for piano lessons, piano classes cost",
        "toc": [
            ("average-cost", "Average Lesson Cost"),
            ("what-affects-rates", "What Affects Rates"),
            ("kids-lessons", "Lessons for Kids"),
            ("private-rates", "Private vs Group"),
            ("hidden-costs", "Hidden Costs"),
            ("save-money", "How to Save"),
            ("faq", "FAQ"),
            ("conclusion", "The Bottom Line"),
        ],
        "faqs": [
            ("What is the average cost of piano lessons", "In the United States the average is about $50 for a 30 minute private lesson, with most teachers charging between $30 and $80. Group classes average $15 to $35 per person."),
            ("How much does it cost for piano lessons for a full year", "A weekly 30 minute private lesson at $50 per session comes to roughly $1,500 to $1,800 for a 36 week year. Group lessons can reduce that to $600 to $1,200."),
            ("Are piano lessons worth the cost", "For most learners, yes. A good teacher corrects technique early, prevents bad habits and keeps you motivated, which speeds progress and reduces frustration."),
        ],
    },
    {
        "slug": "best-beginner-keyboard",
        "cat": "Buying Guide",
        "title": "Best Beginner Keyboard: How to Choose Your First One",
        "desc": "Find the best beginner keyboard for your goals and budget. Compare 88-key weighted pianos, portable keyboards and cheap options, and learn what really matters when you start.",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-11-25",
        "read": "10 min read",
        "seo_title": "Best Beginner Keyboard in 2026: A Simple Buying Guide",
        "full_h1": "Best Beginner Keyboard (How to Choose Your First One)",
        "body_file": "_best_beginner_keyboard_body.html",
        "image": "/assets/img/best-beginner-keyboard/cover.jpg",
        "cover_img": "/assets/img/best-beginner-keyboard/cover.jpg",
        "keywords": "best beginner keyboard, best piano for beginners, recommended keyboards for beginners, electronic piano for beginners, beginner keyboard, good beginner keyboard, best cheap keyboard piano, best music keyboard, 88 key keyboard for beginners",
        "toc": [
            ("what-matters", "What Matters"),
            ("key-count", "How Many Keys"),
            ("weighted-keys", "Weighted vs Touch-Sensitive"),
            ("sounds", "Sounds and Extras"),
            ("budget", "What to Spend"),
            ("space", "Space and Portability"),
            ("try-before", "How to Test in Store"),
            ("faq", "FAQ"),
            ("conclusion", "The Bottom Line"),
        ],
        "faqs": [
            ("What is the best piano for beginners on a budget", "A touch-sensitive 61-key instrument with a sturdy stand is the best value for most beginners. If you can stretch to weighted keys, do so, but do not let the budget stop you from starting. Consistent practice matters more than the instrument in the first year."),
            ("Is an 88 key keyboard necessary for a beginner", "No. An 88 key keyboard for beginners is ideal for classical music and full sheet music, but 61 keys cover most beginner pieces. Choose 88 keys if you want a long-term instrument; choose 61 if space and portability matter more right now."),
            ("Are recommended keyboards for beginners worth paying more for", "Only when the extra money buys better touch, a steadier build or headphones practice. Paying for hundreds of built-in sounds is rarely worth it. A responsive keyboard that you enjoy playing is the feature that actually accelerates learning."),
        ],
    },
    {
        "slug": "best-easy-piano-songs-for-beginners",
        "cat": "Beginner Guide",
        "title": "Best Easy Piano Songs for Beginners",
        "desc": "Discover easy piano songs for beginners that sound great with just a few notes. Learn which tunes to start with, how to practise them and how to build confidence fast.",
        "emoji": "\U0001F3B5",
        "c1": "#E7E5F6", "c2": "#FFF0C9",
        "date": "2026-11-25",
        "read": "11 min read",
        "seo_title": "Best Easy Piano Songs for Beginners (8 Simple Tunes)",
        "full_h1": "Best Easy Piano Songs for Beginners (8 Simple Tunes)",
        "body_file": "_best_easy_piano_songs_body.html",
        "image": "/assets/img/best-easy-piano-songs-for-beginners/cover.jpg",
        "cover_img": "/assets/img/best-easy-piano-songs-for-beginners/cover.jpg",
        "keywords": "best easy piano songs for beginners, easiest songs on piano for beginners, easy things to play on piano, easy keyboard songs, what are easy songs to play on the piano, easy popular songs to play on piano for beginners, basic piano song, easy piano songs to learn, how to play simple piano songs",
        "toc": [
            ("what-makes-easy", "What Makes a Song Easy"),
            ("eight-songs", "8 Songs to Start With"),
            ("practice", "How to Practise"),
            ("faq", "FAQ"),
            ("conclusion", "Start Today"),
        ],
        "faqs": [
            ("What are the easiest songs on piano for complete beginners", "\"Hot Cross Buns\", \"Mary Had a Little Lamb\" and \"Ode to Joy\" are the safest starting points. Each uses five notes or fewer, a steady rhythm and a range that sits comfortably around middle C. You can play them within a first lesson."),
            ("How do I find easy piano songs to learn on my own", "Choose a tune you already know well, then look for a simplified arrangement in C or G major. Familiar melodies are easier to learn because your ear tells you when a note is wrong. Avoid dense arrangements with many chords until your coordination improves."),
            ("Can adults learn these easy keyboard songs quickly", "Yes. Adults usually understand the patterns faster than children, even if their fingers take a little longer to settle. Twenty minutes a day on two or three of these songs is enough to play them smoothly within a couple of weeks."),
        ],
    },
    {
        "slug": "piano-keyboard-layout",
        "cat": "Beginner Guide",
        "title": "Piano Keyboard Layout Explained",
        "desc": "Understand the piano keyboard layout: white keys, black-key groups, note names, octaves and a simple piano keyboard notes chart for beginners.",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-11-26",
        "read": "12 min read",
        "seo_title": "Piano Keyboard Layout Explained: Keys, Notes and Chart",
        "full_h1": "Piano Keyboard Layout Explained (Keys, Notes and Chart)",
        "body_file": "_piano_keyboard_layout_body.html",
        "image": "/assets/img/piano-keyboard-layout/cover.jpg",
        "cover_img": "/assets/img/piano-keyboard-layout/cover.jpg",
        "keywords": "keys on the piano with notes, piano keyboard notes chart, key of the piano, keys on a piano, piano keyboard diagram, picture of full piano keyboard, letters on a piano keyboard, 88 key keyboard keys, piano keys labeled with notes",
        "toc": [
            ("what-is-the-layout", "The Basic Layout"),
            ("white-keys", "White Keys"),
            ("black-keys", "Black Keys"),
            ("finding-notes", "Finding Notes"),
            ("octaves", "Octaves and Range"),
            ("diagram", "Notes Chart"),
            ("practice", "Five-Minute Practice"),
            ("faq", "FAQ"),
            ("conclusion", "The Bottom Line"),
        ],
        "faqs": [
            ("How do I find notes on the piano quickly", "Use the black-key groups as landmarks. The two-black group tells you where C, D and E are; the three-black group tells you where F, G, A and B are. Middle C is the C immediately left of the central group of two, so you can reach any note without counting from the end."),
            ("What is the difference between a piano keyboard and a musical keyboard", "The layout is identical: white keys, black keys and the same repeating note pattern. A piano has 88 weighted keys and hammers that strike strings. Many electronic keyboards have 61 or 76 unweighted or touch-sensitive keys, so the range and feel differ but the positions of notes stay the same."),
            ("Do I need to memorise every key name before I play a song", "No. Most first songs use five notes around middle C. Learn those few positions, play the melody, then add more notes as your pieces require. Note knowledge grows fastest when it is attached to music you actually want to play."),
            ("Are the black keys sharps or flats", "Both, depending on context. The key between C and D is C sharp when you raise C, and D flat when you lower D. It is the same physical key either way; the notation changes to fit the key signature of the piece."),
        ],
    },
    {
        "slug": "learn-all-about-the-g-major-piano-scale",
        "cat": "Beginner Guide",
        "title": "Learn All About the G Major Piano Scale",
        "desc": "Learn the G major piano scale: notes in G major, easy fingering, the g scale pattern and simple G major scale music exercises for beginners.",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-11-27",
        "read": "11 min read",
        "seo_title": "G Major Piano Scale: Notes, Fingering and Music",
        "full_h1": "Learn All About the G Major Piano Scale",
        "body_file": "_g_major_scale_body.html",
        "image": "/assets/img/learn-all-about-the-g-major-piano-scale/cover.jpg",
        "cover_img": "/assets/img/learn-all-about-the-g-major-piano-scale/cover.jpg",
        "keywords": "g major scale piano, major scale key of g, scale in g major, g scale, g major scale music, notes in g major",
        "toc": [
            ("what-is-g-major", "What Is the G Major Scale?"),
            ("notes-in-g-major", "Notes in G Major"),
            ("fingering", "Right-Hand Fingering"),
            ("scale-in-g-major-music", "Scale in G Major Music"),
            ("g-scale-pattern", "The G Scale Pattern"),
            ("practice", "Practice Routine"),
            ("faq", "FAQ"),
            ("conclusion", "The Bottom Line"),
        ],
        "faqs": [
            ("How many sharps are in the G major scale", "One: F sharp. That single sharp is the key signature, so every F you see in G major music is played as F# unless marked with a natural sign. This makes it one of the easiest sharp keys to read."),
            ("What are the notes in G major", "G, A, B, C, D, E and F#, then G again an octave higher. The interval pattern is whole, whole, half, whole, whole, whole, half, the same pattern used by every major scale."),
            ("Is G major easy for beginners", "Yes. The one-sharp signature and comfortable hand position make it a standard early scale. Most learners can play a smooth one-octave version within a week of short daily practice."),
            ("What is the difference between G major and G minor", "G major uses B and E natural, giving it a bright sound. G minor lowers the third to B flat and the sixth to E flat in the natural form, producing a darker colour. The tonic G stays the same."),
        ],
    },
    {
        "slug": "what-is-harmony-in-music",
        "cat": "Music Theory",
        "title": "What Is Harmony in Music?",
        "desc": "Discover what is harmony in music: how intervals, chords and harmony meaning work together, with simple keyboard examples for beginners.",
        "emoji": "\U0001F3B5",
        "c1": "#E7E5F6", "c2": "#FFF0C9",
        "date": "2026-11-27",
        "read": "10 min read",
        "seo_title": "What Is Harmony in Music? A Beginner's Guide",
        "full_h1": "What Is Harmony in Music? A Plain-English Guide",
        "body_file": "_harmony_in_music_body.html",
        "image": "/assets/img/what-is-harmony-in-music/cover.jpg",
        "cover_img": "/assets/img/what-is-harmony-in-music/cover.jpg",
        "keywords": "what is harmony in music, define harmony, harmony music, harmony meaning, harmony defined, harmony in music",
        "toc": [
            ("what-is-harmony", "What Is Harmony?"),
            ("intervals", "Intervals: The Building Blocks"),
            ("chords", "Chords and Progressions"),
            ("harmony-in-music", "Harmony in Music You Know"),
            ("meaning", "Harmony Meaning Beyond Rules"),
            ("practice", "Train Your Ear"),
            ("faq", "FAQ"),
            ("conclusion", "The Bottom Line"),
        ],
        "faqs": [
            ("What is harmony in music in simple terms", "It is the sound created when notes are played together and the way those groups of notes move from one moment to the next. Melody is the horizontal line you sing; harmony is the vertical support underneath it."),
            ("What is the difference between harmony and a chord", "A chord is a group of notes heard at one time. Harmony is the broader subject: it includes the chords, the intervals inside them and the order in which they appear. A chord is a single brick; harmony is the whole structure."),
            ("Why does some harmony sound sad", "Minor thirds and minor chords generally sound darker because of the way their overtones interact. Tempo, register and context also matter, which is why the same minor chord can feel gentle in one song and mournful in another."),
            ("Do I need theory to understand harmony", "No. Listening and playing at the keyboard will teach you a great deal. Theory simply gives names to what your ear already notices and helps you communicate those sounds to other musicians."),
        ],
    },
    {
        "slug": "free-beginner-piano-sheet-music-for-adults",
        "cat": "Beginner Guide",
        "title": "Free Beginner Piano Sheet Music for Adults",
        "desc": "Find free beginner piano sheet music for adults: where to get easy piano sheets, how to choose them and a simple plan to practise each one.",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-11-29",
        "read": "11 min read",
        "seo_title": "Free Beginner Piano Sheet Music for Adults (Easy Piano Sheets)",
        "full_h1": "Free Beginner Piano Sheet Music for Adults (Easy Piano Sheets)",
        "body_file": "_free_beginner_piano_sheet_music_body.html",
        "image": "/assets/img/free-beginner-piano-sheet-music-for-adults/cover.jpg",
        "cover_img": "/assets/img/free-beginner-piano-sheet-music-for-adults/cover.jpg",
        "keywords": "note sheets for piano free, easy piano sheet, free piano sheet music for beginners, piano sheet, piano music sheet, piano sheets for beginners, free note sheets piano",
        "toc": [
            ("what-counts", "What Counts as Free Sheet Music"),
            ("where-to-look", "Where to Find Free Piano Sheets"),
            ("choose-a-sheet", "Choosing the Right Easy Sheet"),
            ("read-the-page", "Reading the Page Without Fear"),
            ("first-piece", "A First Piece in Four Bars"),
            ("practice-plan", "A Simple Practice Plan"),
            ("adults", "Why Adult Beginners Benefit"),
            ("common-mistakes", "Common Mistakes"),
            ("faq", "FAQ"),
            ("conclusion", "Start With One Page"),
        ],
        "faqs": [
            ("Where can I find note sheets for piano free and legal to use", "Start with established piano teaching sites, public-domain score archives, and arrangements explicitly labelled for personal use. Check the licence note on each file, especially for contemporary songs, before you print or share it."),
            ("What is a good easy piano sheet for a first week", "Choose eight to sixteen bars in C major, G major or F major, with mostly quarter and half notes and a melody that stays within an octave. A simple folk tune or a beginner method piece works well."),
            ("Can adults learn from free piano sheet music for beginners", "Yes. Adults usually progress faster when the material is short and clearly graded. Pick one suitable piece, finish it, and move up gradually rather than beginning with advanced arrangements."),
        ],
    },
    {
        "slug": "who-invented-the-piano",
        "cat": "Piano History",
        "title": "Who Invented the Piano?",
        "desc": "Who invented the piano and the pianoforte? Meet Bartolomeo Cristofori, learn why the instrument was invented and follow its story to the modern grand.",
        "emoji": "\U0001F3B9",
        "c1": "#E7E5F6", "c2": "#FFF0C9",
        "date": "2026-11-29",
        "read": "10 min read",
        "seo_title": "Who Invented the Piano? Cristofori and the Pianoforte Story",
        "full_h1": "Who Invented the Piano? The Story of the Pianoforte",
        "body_file": "_who_invented_the_piano_body.html",
        "image": "/assets/img/who-invented-the-piano/cover.jpg",
        "cover_img": "/assets/img/who-invented-the-piano/cover.jpg",
        "keywords": "who invented the piano, who invented pianoforte, who invented the first piano, who created the piano, who made a piano, why was piano invented",
        "toc": [
            ("short-answer", "The Short Answer"),
            ("before-piano", "Before the Piano"),
            ("cristofori", "Cristofori's Hammer Action"),
            ("first-pianoforte", "The First Pianoforte"),
            ("spread", "How the Piano Spread"),
            ("modern", "The Modern Grand"),
            ("why-invented", "Why Was the Piano Invented?"),
            ("myths", "Common Myths"),
            ("faq", "FAQ"),
            ("conclusion", "A Keyboard That Changed Music"),
        ],
        "faqs": [
            ("Who invented the piano", "Bartolomeo Cristofori, an Italian instrument maker at the Medici court in Florence, built the first piano around 1700. Three of his instruments from the 1720s still survive."),
            ("Was the piano invented before or after the harpsichord", "After. The harpsichord and clavichord were already well established. Cristofori's piano combined the familiar keyboard layout with a new hammer action that could vary loudness."),
            ("Why was the piano invented", "To give keyboard players expressive control over volume. A harpsichord plucks strings at a fixed loudness, while the piano's hammers respond to how firmly the keys are played."),
        ],
    },
    {
        "slug": "when-was-the-piano-invented",
        "cat": "Piano History",
        "title": "When Was the Piano Invented?",
        "desc": "When was the piano invented? Get the around-1700 answer, the 1711 first description and a clear timeline from Cristofori's fortepiano to the modern grand piano.",
        "emoji": "\U0001F3B9",
        "c1": "#E7E5F6", "c2": "#FFF0C9",
        "date": "2026-11-30",
        "read": "9 min read",
        "seo_title": "When Was the Piano Invented? The 1700 Timeline Explained",
        "full_h1": "When Was the Piano Invented? (A Simple Timeline)",
        "body_file": "_when_was_the_piano_invented_body.html",
        "image": "/assets/img/when-was-the-piano-invented/cover.jpg",
        "cover_img": "/assets/img/when-was-the-piano-invented/cover.jpg",
        "keywords": "when was the piano invented, when was piano invented, when was the first piano made, piano invention date, history when piano was invented",
        "toc": [
            ("short-answer", "Short Answer: Around 1700"),
            ("before-1700", "Before 1700"),
            ("cristofori-1700", "Cristofori's Hammer Action"),
            ("first-description", "1711: First Description"),
            ("surviving-pianos", "1720s: Surviving Pianos"),
            ("spread", "1730s to 1800: Spread"),
            ("modern-era", "1800s Onward: Modern Piano"),
            ("faq", "FAQ"),
            ("conclusion", "The Date to Remember"),
        ],
        "faqs": [
            ("When was the piano invented", "The piano was invented around 1700 by Bartolomeo Cristofori in Florence, Italy. A written description appeared in 1711, and three of his instruments from the 1720s still survive today."),
            ("Was the piano invented in the 1700s", "Yes. The first working piano dates to around 1700 and the instrument spread through Europe during the 1700s. The modern version with an iron frame came later, in the nineteenth century."),
            ("Why do sources give different dates for the piano's invention", "Because they answer slightly different questions: around 1700 for the first instrument, 1711 for the first printed description, the 1720s for surviving examples, and the 1800s for the modern grand."),
        ],
    },
    {
        "slug": "best-piano-app",
        "cat": "Beginner Guide",
        "title": "Best Piano Learning Apps",
        "desc": "Compare the best piano learning app options for beginners, adults and kids. Find the right piano app with guided lessons, real feedback and realistic practice goals.",
        "emoji": "\U0001F3B9",
        "c1": "#E7E5F6", "c2": "#FFF0C9",
        "date": "2026-12-01",
        "read": "12 min read",
        "seo_title": "Best Piano Learning Apps for Beginners, Adults and Kids",
        "full_h1": "Best Piano Learning Apps (Beginner, Adult and Kids Guide)",
        "body_file": "_best_piano_app_body.html",
        "image": "/assets/img/best-piano-app/cover.jpg",
        "cover_img": "/assets/img/best-piano-app/cover.jpg",
        "keywords": "best piano learning app, best application to learn piano, best app for learning piano, best piano app, best piano training app, best piano learning app for adults, best piano learning app for kids",
        "toc": [
            ("what-counts", "What Makes an App Worth Using"),
            ("adults", "Best for Adults"),
            ("kids", "Best for Kids"),
            ("beginners", "Best App From Zero"),
            ("training", "Piano Training Features"),
            ("features", "Comparing the Options"),
            ("free-vs-paid", "Free vs Paid"),
            ("routine", "A Weekly Routine"),
            ("faq", "FAQ"),
            ("verdict", "Choosing Well"),
        ],
        "faqs": [
            ("What is the best piano learning app for a complete beginner", "The best piano learning app for a complete beginner offers a structured first course, slow-play controls and feedback on what you play. Choose one that starts with note recognition and simple melodies rather than full songs, and make sure it works with the keyboard you own."),
            ("Can I learn piano with an app alone", "Yes, you can make real progress with an app alone, especially in the first year. Add an occasional lesson with a teacher if you want help with technique, posture or a piece that has stalled. Many learners combine an app with a short weekly check-in."),
            ("Does the best piano app work with an acoustic piano", "Many apps use the microphone to hear an acoustic piano, so they work without extra hardware. Some advanced features require a digital keyboard with MIDI or Bluetooth connectivity. Check the app's requirements before subscribing if your instrument is acoustic."),
            ("Are free piano apps good enough", "Free apps are good enough to start and to test whether you enjoy practising. They usually limit lessons or songs. Upgrade when you have used the free material consistently and want a longer path, not simply because a subscription appears attractive."),
        ],
    },
    {
        "slug": "how-to-play-easy-songs-on-piano",
        "cat": "Beginner Guide",
        "title": "How to Play Easy Songs on Piano",
        "desc": "Learn how to play easy songs on piano with a simple method: choose a short arrangement, read the melody in two-bar pieces, add basic chords and play through steadily.",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-12-01",
        "read": "10 min read",
        "seo_title": "How to Play Easy Songs on Piano: A Beginner Method",
        "full_h1": "How to Play Easy Songs on Piano (Step by Step)",
        "body_file": "_how_to_play_easy_songs_on_piano_body.html",
        "image": "/assets/img/how-to-play-easy-songs-on-piano/cover.jpg",
        "cover_img": "/assets/img/how-to-play-easy-songs-on-piano/cover.jpg",
        "keywords": "how to play easy songs on piano, easy songs on piano for beginners, easy piano songs to learn, simple piano songs, easy piano melodies, beginner piano songs with chords",
        "toc": [
            ("choose", "Choosing the Right Song"),
            ("setup", "Set Up Before You Play"),
            ("melody", "Step 1: Learn the Melody"),
            ("rhythm", "Step 2: Count the Rhythm"),
            ("chords", "Step 3: Add Left-Hand Chords"),
            ("hands-together", "Step 4: Hands Together"),
            ("memory", "Step 5: Play Through"),
            ("songs", "Five Good First Pieces"),
            ("routine", "A Practice Plan"),
            ("faq", "FAQ"),
            ("conclusion", "Start Small and Finish"),
        ],
        "faqs": [
            ("How long does it take to play easy songs on piano", "With twenty minutes of focused practice four times a week, most beginners can play a short, simple song in one to two weeks. The exact time depends on the arrangement and on how comfortable you are counting rhythm. Starting with eight-bar pieces makes the first success much faster."),
            ("Can I play easy songs without reading sheet music", "Yes. You can learn by ear, from chord charts, or from note-labeled diagrams. Reading music is still worth learning alongside it, because it lets you pick up new songs without searching for a tutorial each time. Many players do both from the beginning."),
            ("Which hand should I learn first", "Start with the right hand melody. It carries the tune and gives you something recognisable to play quickly. Add the left hand once the melody is secure, usually with a single low note or simple chord on the first beat of each bar."),
            ("Why do my easy songs sound uneven", "Uneven playing almost always comes from rushing the easy bars and slowing down at the hard ones. Practise with a metronome at a tempo where every note is comfortable, and count aloud. Evenness improves faster than speed, and speed follows naturally."),
        ],
    },
    {
        "slug": "how-to-play-simple-piano-tunes",
        "cat": "Beginner Guide",
        "title": "How to Play Simple Piano Tunes",
        "desc": "Learn how to play simple piano tunes with a practical beginner method: find the melody by ear, use three basic chords, keep a steady pulse and build a small repertoire you can actually play.",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-12-02",
        "read": "9 min read",
        "seo_title": "How to Play Simple Piano Tunes: A Beginner Method",
        "full_h1": "How to Play Simple Piano Tunes (A Beginner's Method)",
        "body_file": "_how_to_play_simple_piano_tunes_body.html",
        "image": "/assets/img/how-to-play-simple-piano-tunes/cover.jpg",
        "cover_img": "/assets/img/how-to-play-simple-piano-tunes/cover.jpg",
        "keywords": "how to play simple piano tunes, simple piano tunes, easy piano tunes for beginners, simple piano songs with chords, learn simple piano tunes by ear, simple piano melodies",
        "toc": [
            ("start-here", "Start With a Tune You Can Sing"),
            ("what-makes-simple", "What Makes a Tune Simple"),
            ("ear-first", "Step 1: Find the Melody by Ear"),
            ("three-chords", "Step 2: Three-Chord Toolkit"),
            ("left-hand", "Step 3: Simple Left Hand"),
            ("hands-together", "Step 4: Hands Together"),
            ("tune-list", "Six Tunes to Try"),
            ("week-plan", "A Seven-Day Plan"),
            ("faq", "FAQ"),
            ("conclusion", "One Tune All the Way Through"),
        ],
        "faqs": [
            ("What is the easiest way to play simple piano tunes", "Choose a tune you can already sing, find its first note by ear, and learn it in two-bar pieces with one hand. Add one left-hand chord per bar only when the melody is secure, then practise slowly with a metronome until you can play through without stopping."),
            ("Can I play simple piano tunes without reading sheet music", "Yes. Learning by ear works well for short, familiar melodies, and chord charts can guide the left hand. Reading music is still worth learning alongside it because it lets you pick up unfamiliar tunes without waiting for a tutorial. Many players use both routes from the start."),
            ("How long does it take to learn a simple piano tune", "Most beginners can play an eight-bar tune in one to two weeks with twenty minutes of practice four or five times a week. Tunes with repeated phrases come faster; pieces with jumps or irregular rhythm take longer. A slow, even version is the real milestone."),
            ("Which chords should I learn first for simple tunes", "In C major, learn C, F and G; in G major, learn G, C and D. These three chords cover a large share of beginner melodies. Play them as single low notes first, then as root-and-fifth pairs, and only later as full three-note chords."),
        ],
    },
]

FAQS = [
    {
        "slug": "how-often-should-i-tune-a-piano",
        "q": "How often should I tune a piano",
        "a": "A new piano should be tuned two to four times in its first year as the strings settle. After that, twice a year is a good rhythm for most homes. Pianos in dry or humid climates, or those used for teaching, may need more frequent tuning.",
    },
    {
        "slug": "digital-or-acoustic-piano-for-beginners",
        "q": "Digital or acoustic piano for beginners",
        "a": "A weighted digital piano is the best start for most beginners. It costs less, needs no tuning, fits small spaces and lets you practise with headphones. Choose an acoustic upright when you want a traditional touch and have a dedicated room and a long term budget.",
    },
    {
        "slug": "how-long-does-it-take-to-learn-piano",
        "q": "How long does it take to learn piano",
        "a": "With short daily practice, most players can play a simple two hand song within four to eight weeks. Reaching a confident intermediate level usually takes one to three years. Consistency matters far more than long occasional sessions.",
    },
    {
        "slug": "best-age-to-start-piano-lessons",
        "q": "Best age to start piano lessons",
        "a": "Many children start formal lessons between four and six, once they can focus for a short session and recognise left from right. Adults can start at any age and often progress quickly because they understand practice and choose their own repertoire.",
    },
    {
        "slug": "do-i-need-a-piano-teacher",
        "q": "Do I need a piano teacher",
        "a": "A teacher gives the fastest reliable progress and catches technique problems early. If that is not in the budget, structured method books plus video lessons work well. Either way, regular feedback on what you play is the key ingredient.",
    },
    {
        "slug": "what-is-the-80-20-rule-for-piano",
        "q": "What is the 80/20 rule for piano",
        "a": "The 80/20 rule means roughly 80 percent of your progress comes from 20 percent of your practice. Rather than playing a piece from the top again and again, isolate the few hard passages and repeat them slowly and correctly until they become easy.",
    },
]

# Rich FAQ articles (Q&A structure + Article/FAQPage/BreadcrumbList schema)
FAQ_ARTICLES = [
    {
        "slug": "is-piano-a-string-instrument",
        "title": "Is the Piano a String Instrument?",
        "desc": "Is the piano a string or percussion instrument? Learn how a piano makes sound, which family it belongs to and why both labels are technically correct.",
        "full_h1": "Is the Piano a String Instrument? (String, Percussion or Both?)",
        "seo_title": "Is the Piano a String Instrument? String or Percussion Explained",
        "body_file": "_is_piano_string_body.html",
        "keywords": "is piano a string instrument, is piano a percussion or string instrument, is piano a stringed instrument, what family of instruments does the piano belong to",
        "date": "2026-11-22",
        "read": "7 min read",
        "toc": [
            ("short-answer", "A String Instrument?"),
            ("how-it-works", "How It Makes Sound"),
            ("percussion", "Percussion or String?"),
            ("family", "Which Family?"),
            ("digital", "Digital Pianos"),
            ("faq", "FAQ"),
            ("conclusion", "Bottom Line"),
        ],
        "faqs": [
            ("Is the piano a percussion instrument", "Partly. A felt hammer strikes the strings, so the piano produces sound by percussion. That is why it is sometimes grouped with percussion instruments. But because the vibrating source is a string, most formal classifications still call it a string instrument overall."),
            ("Why is the piano in the string section of an orchestra", "Because its notes come from vibrating strings, the same as violins and cellos. In orchestral writing the piano is treated as a string-toned instrument and is often listed in the string section, even though it is played from a keyboard."),
            ("Is a piano a stringed instrument like a guitar", "It is a stringed instrument in the sense that strings create the sound, but it is not played like a guitar. Guitar strings are plucked with the fingers or a pick, while piano strings are struck by hammers controlled from a keyboard. Both belong to the string family."),
        ],
    },
    {
        "slug": "how-many-keys-on-a-piano",
        "title": "How Many Keys Are on a Piano?",
        "desc": "A full piano has 88 keys: 52 white and 36 black. Learn how many keys, notes and octaves a piano has, why 88 became standard and whether you need all of them.",
        "full_h1": "How Many Keys Are on a Piano? (Notes, Octaves & 88-Key Guide)",
        "seo_title": "How Many Keys Are on a Piano? 88 Keys, Notes & Octaves Explained",
        "body_file": "_many_keys_body.html",
        "keywords": "how many keys on a piano, how many notes on a piano, how many octaves are in a piano, 88 piano keys, how many notes on piano, numbers of piano keys",
        "date": "2026-11-20",
        "read": "8 min read",
        "toc": [
            ("keys-and-notes", "Keys and Notes"),
            ("octaves", "How Many Octaves"),
            ("why-88", "Why 88 Became Standard"),
            ("do-you-need-88", "Do You Need 88 Keys?"),
            ("faq", "FAQ"),
            ("conclusion", "Bottom Line"),
        ],
        "faqs": [
            ("How many keys on a piano are white and how many are black", "A standard piano has 52 white keys and 36 black keys, making 88 in total. The black keys sit in repeating groups of two and three, which is what lets you find any note by touch and sight."),
            ("How many notes on a piano can you play at once", "Technically you can press several keys together, and a full chord uses three or more. In practice, hands can comfortably hold around ten notes at once, though most music uses far fewer."),
            ("Is 61 keys enough to learn piano", "Yes, for the first year or two. A 61-key keyboard covers five octaves and handles beginner pieces, chords and most popular songs. Move to 88 keys when your repertoire needs the extreme low or high notes."),
        ],
    },
    {
        "slug": "are-kawai-pianos-good",
        "title": "Are Kawai Pianos Good?",
        "desc": "Are Kawai pianos good? Explore Kawai build quality, warm tone, responsive action, the K300 and upright range, digital models, prices and how Kawai compares with Yamaha.",
        "full_h1": "Are Kawai Pianos Good? (Quality, Tone, Prices and Kawai vs Yamaha)",
        "seo_title": "Are Kawai Pianos Good? Quality, Tone and Value Explained",
        "body_file": "_are_kawai_pianos_good_body.html",
        "keywords": "kawai piano price, kawai k300, kawai vs yamaha, kawai digital piano, kawai upright piano, best kawai digital piano for beginners",
        "date": "2026-11-24",
        "read": "9 min read",
        "toc": [
            ("short-answer", "Are Kawai Pianos Good?"),
            ("touch", "Action and Touch"),
            ("tone", "Warm Tone"),
            ("upright", "Upright Models"),
            ("digital", "Digital Pianos"),
            ("vs-yamaha", "Kawai vs Yamaha"),
            ("price", "Kawai Piano Price"),
            ("faq", "FAQ"),
            ("conclusion", "Bottom Line"),
        ],
        "faqs": [
            ("Are Kawai pianos good for beginners", "Yes. Kawai builds reliable instruments at several price points, so there are good options for a first piano. Look for at least 88 weighted keys on a digital model, or a taller used upright that has been inspected by a technician."),
            ("Is Kawai better than Yamaha", "Neither is better in every way. Kawai tends to sound warmer and feel slightly heavier, while Yamaha is often brighter and easier to resell. Both are excellent, so the right choice is the one whose touch and tone you prefer."),
            ("How long do Kawai pianos last", "A well cared for Kawai acoustic piano can serve several generations. Solid wooden framing, a rigid plate and carbon fibre action parts make them unusually stable. Regular tuning and sensible climate control protect that lifespan."),
        ],
    },
    {
        "slug": "how-many-keys-are-on-a-piano",
        "title": "How Many Keys Are on a Piano?",
        "desc": "How many keys are on a standard or full-size piano? Get the 88-key answer, the 52 white and 36 black breakdown, and guidance on 61 vs 76 vs 88 keys.",
        "full_h1": "How Many Keys Are on a Piano? (Standard vs Full Size)",
        "seo_title": "How Many Keys Are on a Piano? 88-Key Standard Explained",
        "body_file": "_how_many_keys_are_on_a_piano_body.html",
        "keywords": "how many keys on full piano, how many keys on a standard piano, number of keys on piano, how many keys on piano keyboard, how many keys on a full size piano, how many keys are in a standard piano",
        "date": "2026-11-26",
        "read": "8 min read",
        "toc": [
            ("short-answer", "Short Answer"),
            ("standard-vs-full", "Standard vs Full Size"),
            ("counting-keys", "How Keys Are Counted"),
            ("keyboards", "61, 76 and 88 Keys"),
            ("faq", "FAQ"),
            ("conclusion", "Bottom Line"),
        ],
        "faqs": [
            ("How many keys are on a standard piano", "A standard full-size piano has 88 keys: 52 white and 36 black. Some portable digital instruments are marketed as standard with 61 or 76 keys, so check the specification if the exact count matters."),
            ("How many keys on a full size piano are white and how many are black", "There are 52 white keys and 36 black keys. The black keys sit in repeating groups of two and three, which makes note names easy to find by sight or touch."),
            ("How many keys are in a standard piano keyboard compared with a MIDI controller", "A piano has 88 keys. MIDI controllers commonly come in 25, 49, 61, 76 or 88-key versions. Smaller models are production tools rather than piano replacements; an 88-key controller matches the full playing range."),
            ("Is 88 keys necessary for a beginner", "No. A 61-key keyboard is enough for early lessons, chords and most popular songs. Choose 88 keys if you want one instrument to grow into, play classical repertoire, or enjoy weighted keys and a full sustain range."),
        ],
    },
    {
        "slug": "how-much-do-kawai-upright-pianos-weigh",
        "title": "How Much Do Kawai Upright Pianos Weigh?",
        "desc": "How much does a Kawai upright piano weigh? See the 190-290 kg range, why uprights are heavy, how they compare with grands and digitals, and how to plan a safe move.",
        "full_h1": "How Much Do Kawai Upright Pianos Weigh? (Weight Guide)",
        "seo_title": "How Much Do Kawai Upright Pianos Weigh? Upright Weight Explained",
        "body_file": "_how_much_do_kawai_upright_pianos_weigh_body.html",
        "keywords": "how much does a piano weigh, how much does an upright piano weigh, upright piano weight, how much does a pianola weigh, weight of a piano upright, piano weight, how heavy is an upright piano, kawai upright piano weight",
        "date": "2026-11-30",
        "read": "8 min read",
        "toc": [
            ("short-answer", "Kawai Upright Weight"),
            ("typical-weights", "Typical Weight Ranges"),
            ("why-heavy", "Why Pianos Are Heavy"),
            ("compare", "Upright vs Grand vs Digital"),
            ("moving", "Moving an Upright"),
            ("faq", "FAQ"),
            ("conclusion", "Bottom Line"),
        ],
        "faqs": [
            ("How much does a Kawai upright piano weigh", "Most Kawai uprights fall between roughly 190 and 290 kg (420 to 640 lb). Compact home models are at the lower end and tall studio or concert uprights at the upper end. Check the specification sheet for your exact model before arranging transport."),
            ("How much does an upright piano weigh compared with a digital piano", "An acoustic upright usually weighs 180 to 300 kg, while an 88-key digital piano on a stand is typically 30 to 60 kg and a portable model can be under 20 kg. The difference comes from the iron plate and strings inside the acoustic instrument."),
            ("Can two people move an upright piano", "Not safely in most cases. At 200 to 300 kg and with a high centre of gravity, an upright can tip and cause serious injury or damage. Professional movers with the right equipment and insurance are the sensible choice."),
            ("How much does a pianola weigh", "A pianola is essentially an upright piano with a self-playing mechanism, so it usually falls in the same 180 to 300 kg range as a comparable acoustic upright, sometimes a little heavier because of the player cabinet and mechanism."),
        ],
    },
]

VIDEOS = [
    {
        "slug": "piano-posture-for-beginners",
        "title": "Piano Posture for Beginners",
        "desc": "Sit tall, relax your shoulders and find the right bench height. Good posture prevents tension and makes every note easier to play.",
        "cover_img": "/assets/img/videos/posture-cover.jpg",
        "duration": "6:12",
        "emoji": "\U0001F9D8",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "steps": [
            "Place the bench so your forearms are level with the keyboard when your fingers rest on the keys.",
            "Sit on the front half of the bench with feet flat on the floor and a straight but relaxed back.",
            "Keep elbows slightly away from your body and let your shoulders drop.",
            "Curve your fingers naturally and play from the weight of your arm rather than finger force alone.",
        ],
        "embeds": [
            {"id": "MoiMo6S9CE8", "label": "Sit Position"},
            {"id": "ROM9szRJHpg", "label": "Hand Position"},
            {"id": "eq1-8RWO8S4", "label": "Incorrect Posture"},
            {"id": "EItL4YrvASA", "label": "Correct Posture"},
        ],
    },
    {
        "slug": "finding-middle-c-on-piano",
        "title": "Finding Middle C on a Piano",
        "desc": "Middle C is your home base on the keyboard. Learn two quick ways to find it every time you sit down to play.",
        "cover_img": "/assets/img/videos/middle-c-cover.jpg",
        "duration": "4:35",
        "emoji": "\U0001F3B9",
        "c1": "#E7E5F6", "c2": "#FFF0C9",
        "steps": [
            "Look for the group of two black keys near the centre of the keyboard.",
            "The white key immediately to the left of that pair is middle C.",
            "On a full 88 key piano, middle C is also the fourth C counted up from the lowest note.",
            "Mark it once with a removable sticker if you are new, then remove it as your reading improves.",
        ],
        "copy_first": True,
        "embeds": [
            {"id": "tbslYrPGzQA", "label": "Find Middle C Fast",
             "desc": "Spot middle C the moment you sit down — no counting, no guessing.", "ratio": "9/16"},
            {"id": "W6LnO6m-mss", "label": "Middle C in Seconds",
             "desc": "Another quick visual trick to locate middle C on any keyboard.", "ratio": "9/16"},
            {"id": "ZCIEcgRnMZc", "label": "Keys & Every C Explained",
             "desc": "A complete walkthrough of the keys: where middle C sits, how notes repeat, and how to find every C on a full-size, 36, 49 or 61-key keyboard.", "ratio": "16/9"},
        ],
    },
    {
        "slug": "first-piano-song-tutorial",
        "title": "Your First Piano Song Tutorial",
        "desc": "Put a few notes together in a simple melody you can play in your first week. Slow, even practice is the whole secret.",
        "cover_img": "/assets/img/videos/first-song-cover.jpg",
        "duration": "9:48",
        "emoji": "\U0001F3B5",
        "c1": "#FFF0C9", "c2": "#DFF3E4",
        "steps": [
            "Learn the right hand melody one phrase at a time, three notes at a time.",
            "Practise slowly with a steady count until the notes feel automatic.",
            "Add the left hand only when the melody is comfortable.",
            "Play hands together at a slow tempo, then gradually increase speed.",
        ],
    },
    {
        "slug": "piano-scales-for-beginners",
        "title": "Piano Scales for Beginners",
        "desc": "Start with C major and learn a clean fingering pattern that unlocks dozens of songs and builds coordination.",
        "cover_img": "/assets/img/videos/scales-cover.jpg",
        "duration": "7:20",
        "emoji": "\U0001F3B9",
        "c1": "#E7E5F6", "c2": "#FFF0C9",
        "steps": [
            "Begin on middle C and play only the white keys up to the next C.",
            "Use fingers 1 2 3 1 2 3 4 5 going up, and reverse coming down.",
            "Keep a steady rhythm with a metronome set to a comfortable speed.",
            "Practise hands separately first, then put them together once each is smooth.",
        ],
    },
    {
        "slug": "how-to-play-twinkle-twinkle-little-star-on-the-piano",
        "title": "How to Play Twinkle Twinkle Little Star on the Piano",
        "desc": "A clear lesson on how to play Twinkle Twinkle Little Star on the piano. Learn the simple right hand melody by ear and note, then add an easy left hand accompaniment.",
        "cover_img": "/assets/img/videos/twinkle-cover.jpg",
        "duration": "8:05",
        "emoji": "\U0001F31F",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "steps": [
            "Find middle C, then locate the notes C C G G A A G using the group of two black keys as your guide.",
            "Play the opening phrase one note at a time and say each note name aloud: C C G G A A G, then hold the G for two beats.",
            "Learn the second phrase F F E E D D C and listen for the way it steps down back to the starting note.",
            "Keep the melody in the right hand with fingers 1 and 5 on the repeated C and G notes, using finger 3 for the A.",
            "Add a simple left hand by playing a low C on the first beat of each bar, then try alternating low C and G for a fuller sound.",
            "Put both hands together slowly with a metronome, and only increase the tempo once the notes are even and relaxed.",
        ],
        "intro": "Twinkle Twinkle Little Star is one of the first songs nearly every piano learner meets. It is an easy, beginner-level piece: the melody uses only a few notes, stays in a comfortable range, and repeats a simple pattern, so it suits complete beginners and young children well. Most learners can play the right-hand tune in a single afternoon and put both hands together within a week of short, regular practice. Its slow, familiar tune makes it ideal for building note reading, steady rhythm and confidence at the keyboard before moving on to more demanding pieces.",
        "embeds": [
            {"id": "GgHkBKH1m1Q", "label": "Easy Piano Tutorial",
             "desc": "A slow, note-by-note walkthrough you can play along with.", "ratio": "16/9"},
        ],
        "sheet": {
            "img": "/assets/img/videos/twinkle-sheet.png",
            "note": "Want the full printable score? Download the complete ",
            "anchor": "twinkle twinkle little star piano sheet",
            "url": "https://www.makingmusicfun.net/public/assets/pdf/sheet_music/twinkle-twinkle-little-star-piano-solo.pdf",
        },
    },
    {
        "slug": "how-to-play-happy-birthday-on-piano",
        "title": "How to Play Happy Birthday on Piano",
        "desc": "A simple lesson on how to play Happy Birthday on piano. Learn the melody with one hand first, add easy chords and play it smoothly for any birthday celebration.",
        "duration": "7:40",
        "emoji": "\U0001F389",
        "c1": "#FFF0C9", "c2": "#FBE8F2",
        "steps": [
            "Find middle C just left of the two black keys. The opening of Happy Birthday starts on the F below it, so locate F and place your right thumb there.",
            "Learn the first phrase one note at a time: F F G F, then B flat A. Say the note names aloud as you play so the pattern sticks.",
            "Play the pickup lines slowly: F F G F C B flat A. Keep an even rhythm and do not rush the repeated F notes.",
            "Use fingers 1 1 2 1 4 3 for the opening phrase. Relax the hand between notes and let the thumb stay loose.",
            "Once the melody is comfortable, add a simple left hand chord under the start of each line: B flat major, then F major.",
            "Practise hands together at a slow tempo with a steady count, then increase speed only when the notes and chords feel even.",
        ],
    },
    {
        "slug": "how-to-play-erika-on-piano",
        "title": "How to Play Erika on Piano",
        "desc": "Want to play \"Erika\" on piano without reading sheet music? Follow our easy letter & number notes, virtual keyboard guide, and slow-tempo tips to master the catchy marching melody in minutes!",
        "keywords": "how to play erika on piano, erika piano, erika piano sheet music, erika piano notes, erika piano notes letters",
        "duration": "6:30",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-12-03",
        "seo_title": "How to Play Erika on Piano: Sheet Music & Video Tutorial",
        "sheet_gallery": {
            "title": "Erika Piano Sheet Music",
            "note": "The full score for Herms Niel's German March, shown page by page. Tap any page to open it full size, or download the complete PDF.",
            "pages": [
                {"img": "/assets/img/erika/erika-sheet-1.png", "label": "Page 1"},
                {"img": "/assets/img/erika/erika-sheet-2.png", "label": "Page 2"},
                {"img": "/assets/img/erika/erika-sheet-3.png", "label": "Page 3"},
            ],
            "pdf": "/assets/pdf/erika-german-march-sheet-music.pdf",
        },
        "body_html": '''
      {{SHEET_GALLERY}}

      <h2 id="find-the-numbered-keys">Find the Numbered Keys</h2>
      <p>The keyboard uses seven labels placed across a mixture of white and black keys. The numbers identify keys, not fingers. Pay attention to their positions rather than assuming that every number belongs on a white key.</p>
      <ul>
        <li>1 and 2: the two labeled white keys on the left.</li>
        <li>3: the first labeled black key.</li>
        <li>4: the labeled white key between the positions marked 3 and 5.</li>
        <li>5: the next labeled black key to the right.</li>
        <li>6 and 7: the two labeled white keys farther right.</li>
      </ul>
      <p>If your keyboard is not labeled, use the image as your reference. The important detail is the exact placement of each number, including the two black keys.</p>

      <h2 id="play-the-nine-note-sequence">Play the Nine-Note Sequence</h2>
      <p>Press each numbered key in this order:</p>
      <ol>
        <li>Begin on 5.</li>
        <li>Move right to 7, then back to 6.</li>
        <li>Return to 5.</li>
        <li>Move left to 3, then 2.</li>
        <li>Move back up through 3 and 4.</li>
        <li>Finish on 1.</li>
      </ol>
      <p>For learning the order, you can separate it into three small groups: 5, 7, 6, 5, then 3, 2, 3, then 4, 1. These are practice groups, not rhythm markings. Once the positions feel familiar, connect the groups into one phrase.</p>

      {{MEDIA}}

      <h2 id="use-this-as-a-starting-point">Use This as a Starting Point</h2>
      <p>The number sequence helps you locate the melody notes, but it does not specify note lengths or provide the accompaniment. Use the demonstration to hear how the phrase fits together rather than treating every number as an equally long note.</p>
      <p>To move beyond this short passage, consult the Gymnopédies sheet music on IMSLP for the written rhythm and full piano parts. For now, keep the task simple: find the labeled keys and learn 5, 7, 6, 5, 3, 2, 3, 4, 1.</p>
    ''',
        "embeds": [
            {"id": "QjdpyEz2RQY", "label": "Gymnopédie No. 1 - Erik Satie",
             "desc": "The original piece behind Erika, played as a short demo.", "ratio": "9/16"},
            {"id": "WR6Tzi4A7ws", "label": "Easiest Piano Tutorial Ever",
             "desc": "A slow, beginner-friendly piano demonstration.", "ratio": "9/16"},
            {"id": "WX8YoPReDxA", "label": "Erika on Piano",
             "desc": "The nine-note melody played through from start to finish.", "ratio": "9/16"},
        ],
    },
    {
        "slug": "how-to-play-runaway-on-piano",
        "title": "How to Play Runaway on Piano",
        "desc": "Learn how to play Runaway on piano with a simple right-hand melody, easy left hand chords and a steady rhythm. Follow clear steps and play along at your own pace.",
        "keywords": "how to play runaway on piano, runaway piano tutorial, runaway piano notes, runaway piano easy, learn runaway piano",
        "duration": "8:20",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-11-25",
        "steps": [
            "Find the key centre first. Most easy arrangements of Runaway sit around A minor or C major, so start with your right thumb on A and get comfortable with the shape of the white keys before you learn any notes.",
            "Learn the recurring right hand motif in two bar chunks. Play the first phrase slowly, note by note, and say each note name aloud until the pattern feels automatic, then move to the next phrase.",
            "Add a simple left hand root note on the first beat of every bar: A, F, C and G. Keep it low, steady and relaxed so it supports the melody without overpowering it.",
            "Turn those roots into basic chords once the notes are secure: A minor, F major, C major and G major. Play them together with the right hand melody at a slow tempo.",
            "Practise hands separately before putting them together. Use a metronome set slower than you think you need, and only increase the speed when three clean repeats in a row feel easy.",
            "Shape the dynamics. Play the quiet verses softly and let the chorus open up, using the weight of your arm rather than pressing harder with your fingers.",
            "Practise the transitions between sections, especially the move from verse to chorus. Loop just the two bars around each change until the hands know where to go without thinking.",
            "Play the whole arrangement from start to finish once a day. Record yourself to catch uneven notes, then fix the hardest bar first rather than replaying the whole piece.",
        ],
    },
    {
        "slug": "how-to-play-on-piano-jingle-bells",
        "title": "How to Play Jingle Bells on Piano",
        "desc": "Learn how to play Jingle Bells on piano with a simple right-hand melody, easy left-hand chords and clear step-by-step practice for beginners.",
        "keywords": "how to play on piano jingle bells, jingle bells piano tutorial, jingle bells piano notes, jingle bells piano easy, learn jingle bells piano",
        "duration": "7:30",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-11-27",
        "steps": [
            "Find the starting note first. Most easy arrangements of Jingle Bells sit in C major, so place your right thumb on middle C. The melody stays within a small range around C, which makes it a good first song for new players.",
            "Learn the opening phrase in four-note groups. The tune begins E E E, E E E, E G C D E. Play each group slowly with fingers 3 3 3, 3 3 3, 3 5 1 2 3, and say the note names aloud until the shape feels familiar.",
            "Practise the second phrase: F F F F, F E E E, E D D E, D G. Keep the rhythm even and count aloud. The repeated notes are easy to rush, so use a metronome set well below the final tempo.",
            "Add the chorus answer phrase: G G G G, G E E E, E D D E, D C. This is the moment the melody comes back home to C. Playing the last note firmly will make the phrase sound complete.",
            "Keep the left hand simple. Play a single low C on the first beat of each bar, then add G as a second root when the melody moves toward the chorus. One note per bar is plenty at first.",
            "Turn the roots into chords once the melody is secure: C major under the verses and G major under the chorus. Play them softly so the right-hand tune stays clearly on top.",
            "Practise hands separately, then put them together two bars at a time. Loop the bars around each change until the hands move without hesitating, and only then increase the tempo.",
            "Play the whole tune from start to finish once a day. Record yourself, listen for uneven repeated notes and fix the hardest phrase first. Smooth, steady playing sounds better than rushing.",
        ],
    },
    {
        "slug": "how-to-play-mary-had-a-little-lamb-on-piano",
        "title": "How to Play Mary Had a Little Lamb on Piano",
        "desc": "Learn how to play Mary Had a Little Lamb on piano with a simple right-hand melody, easy fingering and clear step-by-step practice for beginners.",
        "keywords": "how to play mary had a little lamb on piano, mary had a little lamb piano tutorial, mary had a little lamb piano notes, easy piano songs for beginners",
        "duration": "6:45",
        "emoji": "\U0001F3B9",
        "c1": "#FFF0C9", "c2": "#E7E5F6",
        "date": "2026-11-29",
        "copy_first": True,
        "steps": [
            "Find middle C first. On an 88-key piano, it sits just to the left of the group of two black keys near the centre. This familiar tune is usually arranged in C major, so all of the melody notes are white keys.",
            "Learn the opening phrase: E D C D E E E. Play it with fingers 3 2 1 2 3 3 3 on the right hand, and say the letter names aloud until the shape feels automatic.",
            "Practise the answering phrase: D D D, E E E, E D C D E E E. Keep the repeated notes steady by counting one-two-three aloud. Rushing the repeated Es is the most common mistake.",
            "Add the last line: D D E D C. End on C with a firm, relaxed finger so the phrase sounds finished. The whole melody is only three short lines, which makes it ideal for a first lesson.",
            "Keep the left hand simple. Play one low C under the first bar and one low G under the second, then return to C. One bass note per bar is enough; you can add simple C and G chords later.",
            "Practise hands separately for a few minutes, then put them together two bars at a time. Set a metronome to a slow tempo and only speed up when three clean repeats in a row feel easy.",
            "Play the tune from start to finish once a day. Record yourself and listen for uneven repeated notes or a tense wrist, then fix the hardest bar first instead of replaying the whole song.",
        ],
    },
    {
        "slug": "how-to-play-megalovania-on-piano",
        "title": "How to Play Megalovania on Piano",
        "desc": "Learn how to play Megalovania on piano with a clear route: the driving main motif, a simple left-hand pattern, slow practice and a steady plan for building speed.",
        "keywords": "how to play megalovania on piano, megalovania piano tutorial, megalovania piano notes, megalovania easy piano, megalovania piano chords",
        "duration": "8:30",
        "emoji": "\U0001F3B5",
        "c1": "#E7E5F6", "c2": "#FFF0C9",
        "date": "2026-12-01",
        "copy_first": True,
        "steps": [
            "Choose a beginner arrangement first. Most easy versions place the piece in A minor or D minor and reduce the famous motif to single notes in the right hand. Print one clear version and stay with it; switching arrangements midway costs more time than it saves.",
            "Map the main motif before playing. It opens with repeated notes followed by a short rising figure and a quick drop. Clap the rhythm and count it aloud so the repeated notes stay even rather than rushing.",
            "Learn the motif in three-note groups. Play each group slowly with fingers 1 2 3 or the fingering printed in your arrangement, then join two groups together. Stop before your hand feels tense; short repeats build accuracy.",
            "Find the note names under your fingers. Identify the first note and the highest note of the motif, then connect the shape you hear to the keys you see. This takes a few minutes and makes everything after it easier.",
            "Keep the left hand simple at first. A low root note on the first beat of each bar, or a root-and-fifth pairing, supports the melody without fighting it. Add fuller chords only when the right hand runs smoothly.",
            "Practise hands separately until both are secure, then join them two bars at a time with a metronome. Start around 60 bpm. Increase the tempo by a few notches only after three clean repeats at the current speed.",
            "Work on the fastest passage with a slow-motion routine: play it once slowly and evenly, once at a medium pace, then once slowly again. Ending on a clean slow version prevents the mistake from settling in.",
            "Play the whole arrangement from start to finish once a day without stopping, even if a note is missed. Record yourself every few days and listen for uneven repeated notes or a stiff wrist. Steady rhythm makes this piece sound far more impressive than raw speed.",
        ],
    },
    {
        "slug": "how-to-play-bohemian-rhapsody-on-piano",
        "title": "How to Play Bohemian Rhapsody on Piano",
        "desc": "Learn how to play Bohemian Rhapsody on piano with a simplified route: the opening chords, the piano ballad, the operatic section and a steady plan for building the whole arrangement.",
        "keywords": "how to play bohemian rhapsody on piano, bohemian rhapsody piano tutorial, bohemian rhapsody piano notes, bohemian rhapsody easy piano, bohemian rhapsody piano chords",
        "duration": "12:00",
        "emoji": "\U0001F3B5",
        "c1": "#E7E5F6", "c2": "#FFF0C9",
        "date": "2026-12-02",
        "copy_first": True,
        "steps": [
            "Choose a simplified arrangement before you start. The original shifts between an a cappella opening, a piano ballad, an operatic section and a rock finale. A beginner version keeps one home key — often B flat, or C major if it has been transposed — and reduces each section to block chords and a single-line melody. Print one version and stay with it.",
            "Map the four sections on the score before playing a note. Mark where the ballad begins, where the fast operatic passages start, and where the rock section returns. Knowing the shape of the piece stops you from treating it as one long impossible page.",
            "Learn the opening as sustained chords. The a cappella introduction is really a chord progression, not a melody to pick out note by note. Play one chord per phrase with a relaxed wrist, hold it for its full value, and listen to how each chord answers the previous one.",
            "Move into the piano ballad with a broken-chord left hand. Play the root, then the upper notes of the chord, rather than a solid block. Keep the right-hand melody quiet and even; this section works because of its steady pulse, not because of volume.",
            "Practise the operatic section in four-bar chunks with a metronome around 60 bpm. These passages are short, detached chord statements separated by rests. Count the rests aloud and mark your entry points in the score, because most mistakes here come from entering a bar too early.",
            "Keep the rock section rhythmic and simple. A root-and-fifth pairing or a single repeated low note in the left hand supports the melody without fighting it. Hold steady eighth notes even when the right hand gets busy; the drive of the piece comes from that regular pulse.",
            "Build the finale in layers. Learn the slow build first with chords only, then add the melody line, then the final sustained chord. Do not try to play every note loudly at once — save the full sound for the last bar.",
            "Practise hands separately for each section, then join two bars at a time. When two bars are clean, connect four. If the coordination breaks down, slow the metronome rather than repeating the mistake at speed. Ten clean repeats at a slow tempo are worth more than twenty rushed attempts.",
            "Once every section is secure, play the complete arrangement from start to finish once a day without stopping, even if a note is missed. Record yourself every few days and listen for uneven rhythm or a stiff wrist. This piece sounds far more impressive when the tempo stays steady than when individual passages are rushed.",
        ],
    },
]

# ---------------------------- shared partials ----------------------------

def head(title, description, jsonld="", keywords="", canonical="/", og_image=""):
    kw = ('<meta name="keywords" content="%s">' % html.escape(keywords, quote=True)) if keywords else ""
    ogimg = ('<meta property="og:image" content="%s">' % img_ver("https://" + SITE + og_image)) if og_image else ""
    t_esc = html.escape(title, quote=True)
    d_esc = html.escape(description, quote=True)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<meta name="description" content="{d_esc}">
{kw}
<meta property="og:title" content="{t_esc}">
<meta property="og:description" content="{d_esc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Bigloong">
{ogimg}<link rel="canonical" href="https://{SITE}{canonical}">
<link rel="icon" type="image/png" href="/assets/img/favicon.png">
<link rel="shortcut icon" href="/favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;500;600;700;800&family=Poppins:wght@500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v={CSS_VER}">
{jsonld}
<script defer src="https://www.pvuv.ai/f.js"
data-site="UQh7SnYR"
data-api="https://in.pvuv.ai"></script>
</head>
<body>
'''

def breadcrumb(crumbs):
    parts = []
    for i, (label, url) in enumerate(crumbs):
        if url:
            parts.append(f'<a href="{url}">{label}</a>')
        else:
            parts.append(f'<span class="cur">{label}</span>')
        if i < len(crumbs) - 1:
            parts.append('<span class="sep"></span>')
    return f'''<div class="breadcrumb"><div class="wrap">
{''.join(parts)}
</div></div>'''

def header(active=""):
    def cls(name):
        return "nav-link active" if active == name else "nav-link"
    return f'''<header class="site-header"><div class="wrap">
<nav class="nav">
  <a href="https://bigloong.net" class="brand"><img class="brand-mark" src="/assets/img/favicon.png" alt="Bigloong">bigloong</a>
  <button class="menu-toggle" aria-label="Menu"><span></span><span></span><span></span></button>
  <ul class="nav-links">
    <li><a href="/blog/" class="{cls('blog')}">Blog</a></li>
    <li><a href="/faq/" class="{cls('faq')}">FAQ</a></li>
    <li><a href="/video-tutorial/" class="{cls('video')}">Video Tutorial</a></li>
    <li class="has-drop"><a href="/about-us/" class="{cls('more')}">More <span class="caret"></span></a>
      <div class="dropdown">
        <a href="/about-us/"><span class="ico">i</span>About Us</a>
        <a href="/privacy/"><span class="ico">&#128274;</span>Privacy</a>
        <a href="/contact-us/"><span class="ico">&#9993;</span>Contact Us</a>
        <a href="/terms/"><span class="ico">&#167;</span>Terms</a>
        <a href="/tool/free-online-metronome-for-piano/"><span class="ico">&#9835;</span>Free Metronome</a>
      </div>
    </li>
    <li><a href="/blog/" class="btn btn-primary btn-sm nav-cta">Explore guides</a></li>
  </ul>
</nav>
</div></header>'''

def footer():
    return f'''<footer class="site-footer"><div class="wrap">
<div class="footer-grid">
  <div class="footer-brand">
    <a href="https://bigloong.net" class="brand"><img class="brand-mark" src="/assets/img/favicon.png" alt="Bigloong">bigloong</a>
    <p>Practical piano guides, clear tutorials and honest buying advice. Made for players who want to spend less time guessing and more time playing.</p>
  </div>
  <div class="footer-col">
    <h4><a href="/tool/">Tools</a></h4>
    <a href="/tool/free-online-metronome-for-piano/">Free metronome</a>
  </div>
  <div class="footer-col">
    <h4><a href="/blog/">Blog</a></h4>
    <a href="/blog/how-to-start-learning-piano/">Start learning piano</a>
    <a href="/blog/how-much-does-a-piano-cost/">Piano prices</a>
    <a href="/blog/piano-finger-exercises-for-beginners/">Finger exercises</a>
    <a href="/blog/how-to-read-sheet-music-piano/">Read sheet music</a>
  </div>
  <div class="footer-col">
    <h4><a href="/faq/">Video Tutorial</a></h4>
    <a href="/video-tutorial/how-to-play-twinkle-twinkle-little-star-on-the-piano/">Twinkle Twinkle</a>
    <a href="/video-tutorial/how-to-play-happy-birthday-on-piano/">Happy Birthday</a>
    <a href="/video-tutorial/finding-middle-c-on-piano/">Finding middle C</a>
    <a href="/video-tutorial/how-to-play-erika-on-piano/">Play Erika</a>
  </div>
  <div class="footer-col">
    <h4>About Bigloong</h4>
    <a href="/about-us/">About us</a>
    <a href="/contact-us/">Contact us</a>
    <a href="/privacy/">Privacy</a>
    <a href="/terms/">Terms</a>
    <a href="/faq/">FAQs</a>
  </div>
</div>
<div class="footer-bottom">
  <span>&copy; 2026 Bigloong. All rights reserved. &middot; <a href="/about-us/">About</a> &middot; <a href="/privacy/">Privacy</a> &middot; <a href="/contact-us/">Contact</a> &middot; <a href="/terms/">Terms</a></span>
  <span>Questions? Email us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</span>
</div>
</div></footer>
<script src="/assets/js/main.js?v={JS_VER}"></script>
</body>
</html>'''

def page(title, description, body, active="", crumbs=None, jsonld="", keywords="", canonical="/", og_image=""):
    crumb_html = breadcrumb(crumbs) if crumbs else ""
    return (head(title, description, jsonld, keywords, canonical, og_image)
            + header(active) + crumb_html + body + footer())

def ld_breadcrumb(crumbs):
    items = []
    for i, (label, url) in enumerate(crumbs):
        items.append({
            "@type": "ListItem",
            "position": i + 1,
            "name": label,
            "item": "https://" + SITE + (url if url else "/")
        })
    obj = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

def write(relpath, content):
    path = os.path.join(ROOT, relpath)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", relpath)

_MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
           "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def fmt_date(iso):
    """2026-11-22 -> Nov 22, 2026"""
    y, m, d = iso.split("-")
    return f"{_MONTHS[int(m) - 1]} {int(d)}, {y}"


def post_card(p, show_date=False):
    cover = p.get("cover_img")
    if cover:
        thumb = (f'<div class="post-thumb post-thumb-cover">'
                 f'<img src="{img_ver(cover)}" alt="{p["title"]}" loading="lazy">'
                 f'<span class="cat">{p["cat"]}</span></div>')
    else:
        thumb = (f'<div class="post-thumb" style="--c1:{p["c1"]};--c2:{p["c2"]}">'
                 f'<span class="cat">{p["cat"]}</span>'
                 f'<span class="thumb-emoji">{p["emoji"]}</span></div>')
    date_html = (f'<time class="post-date" datetime="{p["date"]}">{fmt_date(p["date"])}</time>'
                 if show_date else "")
    return f'''<article class="post-card">
  {thumb}
  <div class="post-body">
    <h3><a href="/blog/{p['slug']}/">{p['title']}</a></h3>
    <p>{p['desc']}</p>
    <div class="post-meta">
      <img class="author" src="/assets/img/author-avatar.png" alt="Alice Baker">
      <span>{AUTHOR}</span>
      <span>&middot;</span>
      <span>{p['read']}</span>
      {date_html}
    </div>
    <a class="read-link" href="/blog/{p['slug']}/">Read guide <span class="arrow">&rarr;</span></a>
  </div>
</article>'''


def related_cards(slug, n=3):
    """Related Articles: recommend n other blog posts, never the current one.

    Rotate the slice by the current post's position so each article shows a
    different set of recommendations (all valid internal blog links).
    """
    others = [p for p in POSTS if p["slug"] != slug]
    if not others:
        return ""
    idx = next((i for i, p in enumerate(POSTS) if p["slug"] == slug), 0)
    picked = [others[(idx + k) % len(others)] for k in range(min(n, len(others)))]
    return "".join(post_card(p) for p in picked)


# ---------------------------- pages ----------------------------

def build_home():
    cards = "".join(post_card(p) for p in POSTS[:3])
    faq_preview = "".join(f'''<div class="faq-item">
      <button class="faq-q">{f['q']}<span class="plus">+</span></button>
      <div class="faq-a"><p>{f['a']}</p></div>
    </div>''' for f in FAQS[:3])
    videos = [
        {"id":"Fs4LZFKoXqo","title":"Raindrops &mdash; Calm Piano Tutorial","channel":"Soothing Tutorials","tag":"SIGHT-PLAYING","url":"https://www.youtube.com/watch?v=Fs4LZFKoXqo&amp;list=PLQ_PIlf6OzqLlGAej0q49Tvip9wlqZoj0"},
        {"id":"QBH6IpRkVDs","title":"Piano for Beginners, Lesson 1: The Keyboard","channel":"Bill Hilton","tag":"BEGINNER LESSON","url":"https://www.youtube.com/watch?v=QBH6IpRkVDs&amp;list=PLpOuhygfD7QnP46wUgQudOySX_z2UOhXs"},
        {"id":"Yv-W4ezHvH0","title":"Full 10-Hour Piano Course for Beginners","channel":"Zak Serroukh","tag":"FULL COURSE","url":"https://www.youtube.com/watch?v=Yv-W4ezHvH0"},
    ]
    video_cards = "".join(f'''<a class="video-card" href="{v['url']}" target="_blank" rel="noopener noreferrer">
      <div class="video-thumb">
        <img src="/assets/img/videos/{v['id']}.webp" alt="{v['title']}" loading="lazy">
        <span class="video-play">&#9654;</span>
        <span class="video-tag">{v['tag']}</span>
      </div>
      <div class="video-info">
        <h4 class="video-title">{v['title']}</h4>
        <span class="video-channel">{v['channel']}</span>
      </div>
    </a>''' for v in videos)
    body = f'''<main>
<section class="hero">
  <div class="staff-lines"></div>
  <div class="wrap">
    <span class="hero-badge"><span class="pulse"></span> Piano guides for real players</span>
    <h1>Learn piano with<br><span class="hero-word" aria-label="Bigloong">Bigloong<span class="hero-caret" aria-hidden="true"></span></span></h1>
    <p class="lede">Clear piano guides, honest buying advice and short video tutorials. From your first note to your first song, we help you enjoy the journey.</p>
    <div class="hero-actions">
      <a href="/blog/" class="btn btn-primary">Browse piano guides <span>&rarr;</span></a>
      <a href="/video-tutorial/" class="btn btn-ghost">Watch video tutorials</a>
      <a href="/tool/free-online-metronome-for-piano/" class="btn btn-ghost"><span aria-hidden="true">&#9835;</span> Try Online Free Metronome</a>
    </div>
  </div>
</section>

<section class="section section-soft"><div class="wrap">
  <div class="section-head">
    <span class="eyebrow">Start here</span>
    <h2>Find your next step at the piano</h2>
    <p>Whether you are choosing a first keyboard, learning a new song or tuning an acoustic piano, there is a clear guide waiting for you.</p>
  </div>
  <div class="grid grid-3">
    <div class="card"><div class="icon">&#127929;</div><span class="badge-tag">Blog</span><h3>In depth guides</h3><p>Long form piano guides written in plain language, from first notes to choosing the right instrument.</p></div>
    <div class="card"><div class="icon">&#127909;</div><span class="badge-tag">Video</span><h3>Video tutorials</h3><p>Short, focused lessons that show you the posture, the note or the technique without the filler.</p></div>
    <div class="card"><div class="icon">&#10067;</div><span class="badge-tag">FAQ</span><h3>Quick answers</h3><p>Straight answers to the questions every new piano player asks, from tuning to practice time.</p></div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="section-head">
    <span class="eyebrow">Latest posts</span>
    <h2>Fresh from the blog</h2>
    <p>New piano guides written by {AUTHOR} and the Bigloong team.</p>
  </div>
  <div class="grid grid-3">{cards}</div>
  <div style="text-align:center;margin-top:38px">
    <a href="/blog/" class="btn btn-ghost">See every guide <span>&rarr;</span></a>
  </div>
</div></section>

<section class="section section-soft"><div class="wrap">
  <div class="video-strip">
    <div class="video-strip-head">
      <span class="eyebrow">Watch &amp; learn</span>
      <h3>A library of piano videos worth your time</h3>
      <p>From calm sight-reading to full beginner courses, we collect the piano learning videos that actually help you play.</p>
    </div>
    <div class="grid grid-3">{video_cards}</div>
  </div>
</div></section>

<section class="section section-soft"><div class="wrap">
  <div class="section-head"><span class="eyebrow">FAQs</span><h2>Quick answers</h2></div>
  <div class="faq-list">{faq_preview}</div>
  <div style="text-align:center;margin-top:32px"><a href="/faq/" class="btn btn-ghost">All frequently asked questions</a></div>
</div></section>

''' + advice_form() + '''
</main>'''
    write("index.html", page("Bigloong | Piano Guides That Make You Want to Play",
        "Clear piano guides, honest buying advice, video tutorials and FAQs. Learn piano with confidence on Bigloong.",
        body, active="home", keywords="piano guides, learn piano, piano for beginners, piano tutorials, Bigloong"))

def build_blog():
    cards = "".join(post_card(p, show_date=True) for p in POSTS)
    body = f'''<main>
<section class="page-intro"><div class="wrap">
  <span class="eyebrow">The blog</span>
  <h1>Piano guides worth your time</h1>
  <p>Detailed piano guides and honest advice, written by {AUTHOR} and updated as your playing grows.</p>
</div></section>
<section class="section"><div class="wrap">
  <div class="grid grid-3">{cards}</div>
</div></section>
<div class="section"><div class="cta-band">
  <h2>Need a hand with something specific</h2>
  <p>Send us a message and we will point you toward the right guide or make one for you.</p>
  <div class="actions"><a href="/contact-us/" class="btn btn-primary">Contact us</a></div>
</div></div>
</main>'''
    crumbs = [("Home", "/"), ("Blog", None)]
    write("blog/index.html", page("Blog | Bigloong",
        "Browse all piano guides, playing tips and buying advice from Bigloong.", body,
        active="blog", crumbs=crumbs, jsonld=ld_breadcrumb(crumbs), canonical="/blog/"))

def build_article(p):
    slug = p["slug"]
    with open(os.path.join(ROOT, p["body_file"]), encoding="utf-8") as f:
        body_html = f.read()
    toc_html = "".join(f'<a href="#{i}">{t}</a>' for i, t in p["toc"])
    article_ld = {
        "@context": "https://schema.org", "@type": "Article",
        "headline": p["full_h1"], "description": p["desc"],
        "author": {"@type": "Person", "name": AUTHOR, "image": "https://" + SITE + "/assets/img/author-avatar.png"},
        "publisher": {"@type": "Organization", "name": "Bigloong"},
        "datePublished": p["date"], "dateModified": p["date"],
        "image": img_ver("https://" + SITE + p["image"]),
        "mainEntityOfPage": "https://" + SITE + "/blog/" + slug + "/"
    }
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q,
                              "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faqs"]]}
    ld = ('<script type="application/ld+json">' + json.dumps(article_ld, ensure_ascii=False) + '</script>'
          + '<script type="application/ld+json">' + json.dumps(faq_ld, ensure_ascii=False) + '</script>')
    crumbs = [("Home", "/"), ("Blog", "/blog/"), (p["title"], None)]
    crumb_ld = ld_breadcrumb(crumbs)
    ld += crumb_ld
    cover = p.get("cover_img")
    if cover:
        cover_block = (f'<a class="article-cover article-cover-img" href="{img_ver(cover)}" target="_blank" rel="noopener">'
                       f'<img src="{img_ver(cover)}" alt="{p["title"]}" loading="eager"></a>')
    else:
        cover_block = (f'<div class="article-cover" style="background:linear-gradient(145deg,{p["c1"]},{p["c2"]})">'
                       f'{p["emoji"]}</div>')
    body = f'''<main>
<section class="section"><div class="wrap">
<div class="article article-lr">
  <div class="article-main">
    <span class="eyebrow">{p['cat']}</span>
    <h1>{p['full_h1']}</h1>
    <div class="article-meta">
      <img class="author" src="/assets/img/author-avatar.png" alt="Alice Baker">
      <span>By {AUTHOR}</span>
      <span>&middot;</span>
      <span>{p['read']}</span>
    </div>
    <div class="prose">{body_html}</div>
  </div>
  <aside class="article-side">
    {cover_block}
    <div class="toc"><div class="toc-box">
      <h4>On this page</h4>
      {toc_html}
    </div></div>
  </aside>
</div>
</div></section>
<section class="section section-soft"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Keep exploring</span><h2>Related Articles</h2></div>
  <div class="grid grid-3">{related_cards(slug)}</div>
</div></section>
</main>'''
    canonical = "/blog/" + slug + "/"
    write("blog/%s/index.html" % slug,
          page(p["seo_title"], p["desc"], body, active="blog",
               crumbs=crumbs, jsonld=ld, keywords=p["keywords"], canonical=canonical,
               og_image=p.get("cover_img", "") or p.get("image", "")))

def build_faq_index():
    items = "".join(f'''<div class="faq-item">
      <button class="faq-q">{f['q']}<span class="plus">+</span></button>
      <div class="faq-a"><p>{f['a']}</p></div>
    </div>''' for f in FAQS)
    cards = "".join(f'''<article class="post-card faq-card">
  <div class="post-body">
    <h3><a href="/faq/{f['slug']}/">{f['q']}</a></h3>
    <p>{f['a'][:150]}...</p>
    <a class="read-link" href="/faq/{f['slug']}/">Read answer <span class="arrow">&rarr;</span></a>
  </div>
</article>''' for f in FAQS)
    cards += "".join(f'''<article class="post-card faq-card">
  <div class="post-body">
    <h3><a href="/faq/{f['slug']}/">{f['title']}</a></h3>
    <p>{f['desc'][:150]}...</p>
    <a class="read-link" href="/faq/{f['slug']}/">Read guide <span class="arrow">&rarr;</span></a>
  </div>
</article>''' for f in FAQ_ARTICLES)
    ld_obj = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": f["q"],
                              "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in FAQS]}
    ld = '<script type="application/ld+json">' + json.dumps(ld_obj, ensure_ascii=False) + '</script>'
    crumbs = [("Home", "/"), ("FAQ", None)]
    ld += ld_breadcrumb(crumbs)
    body = f'''<main>
<section class="page-intro"><div class="wrap">
  <span class="eyebrow">Help centre</span>
  <h1>Frequently asked questions</h1>
  <p>Quick answers about learning piano, buying an instrument and practising well.</p>
  <div class="help-search">
    <svg class="search-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><line x1="20" y1="20" x2="16.65" y2="16.65"></line></svg>
    <input id="faqSearch" type="search" placeholder="Search for articles..." aria-label="Search frequently asked questions" autocomplete="off">
  </div>
</div></section>
<section class="section"><div class="wrap">
  <div class="grid grid-3 faq-grid">{cards}</div>
  <p id="faqNoResults" class="faq-empty" hidden>No answers found. Try a different phrase, or <a href="/contact-us/">contact us</a>.</p>
</div></section>
<section class="section section-soft"><div class="wrap">
  <div class="section-head"><span class="eyebrow">In brief</span><h2>Common questions, answered</h2></div>
  <div class="faq-list">{items}</div>
</div></section>
<div class="section"><div class="cta-band">
  <h2>Still have a question</h2>
  <p>We are happy to help. Reach out and we will get back to you.</p>
  <div class="actions"><a href="/contact-us/" class="btn btn-primary">Contact us</a></div>
</div></div>
<script>
(function(){{
  var input = document.getElementById('faqSearch');
  if (!input) return;
  var cards = [].slice.call(document.querySelectorAll('.faq-grid .faq-card'));
  var empty = document.getElementById('faqNoResults');
  input.addEventListener('input', function(){{
    var q = this.value.trim().toLowerCase(), shown = 0;
    cards.forEach(function(c){{
      var hit = !q || c.textContent.toLowerCase().indexOf(q) !== -1;
      c.hidden = !hit;
      if (hit) shown++;
    }});
    empty.hidden = !(q && shown === 0);
  }});
}})();
</script>
</main>'''
    write("faq/index.html", page("FAQ | Bigloong", "Answers to common questions about learning piano, piano prices and practice.",
          body, active="faq", crumbs=crumbs, jsonld=ld, canonical="/faq/"))

def build_faq_detail(f):
    slug = f["slug"]
    related = [x for x in FAQS if x["slug"] != slug][:3]
    related_html = "".join(f'<a class="read-link" href="/faq/{r["slug"]}/">{r["q"]} <span class="arrow">&rarr;</span></a>' for r in related)
    ld_obj = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": f["q"],
                              "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}]}
    crumbs = [("Home", "/"), ("FAQ", "/faq/"), (f["q"], None)]
    ld = '<script type="application/ld+json">' + json.dumps(ld_obj, ensure_ascii=False) + '</script>' + ld_breadcrumb(crumbs)
    body = f'''<main>
<section class="section"><div class="wrap">
<div class="article single-col">
  <div class="article-main">
    <span class="eyebrow">FAQ</span>
    <h1>{f['q']}</h1>
    <div class="article-meta"><img class="author" src="/assets/img/author-avatar.png" alt="Alice Baker"><span>By {AUTHOR}</span></div>
    <div class="prose"><p class="article-lead">{f['a']}</p></div>
    <div class="related-box"><h4>Related questions</h4>{related_html}</div>
  </div>
</div>
</div></section>
''' + advice_form() + '''
</main>'''
    canonical = "/faq/" + slug + "/"
    write("faq/%s/index.html" % slug,
          page(f["q"] + " | Bigloong FAQ", f["a"][:160], body, active="faq",
               crumbs=crumbs, jsonld=ld, canonical=canonical))

def build_faq_article(f):
    """Long-form FAQ article with Article + FAQPage + BreadcrumbList schema."""
    slug = f["slug"]
    with open(os.path.join(ROOT, f["body_file"]), encoding="utf-8") as fh:
        body_html = fh.read()
    toc_html = "".join(f'<a href="#{i}">{t}</a>' for i, t in f["toc"])
    article_ld = {
        "@context": "https://schema.org", "@type": "Article",
        "headline": f["full_h1"], "description": f["desc"],
        "author": {"@type": "Person", "name": AUTHOR, "image": "https://" + SITE + "/assets/img/author-avatar.png"},
        "publisher": {"@type": "Organization", "name": "Bigloong"},
        "datePublished": f["date"], "dateModified": f["date"],
        "mainEntityOfPage": "https://" + SITE + "/faq/" + slug + "/"
    }
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q,
                              "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in f["faqs"]]}
    crumbs = [("Home", "/"), ("FAQ", "/faq/"), (f["title"], None)]
    ld = ('<script type="application/ld+json">' + json.dumps(article_ld, ensure_ascii=False) + '</script>'
          + '<script type="application/ld+json">' + json.dumps(faq_ld, ensure_ascii=False) + '</script>'
          + ld_breadcrumb(crumbs))
    cover_block = (f'<div class="article-cover" style="background:linear-gradient(145deg,#FFF0C9,#E7E5F6)">&#127929;</div>')
    body = f'''<main>
<section class="section"><div class="wrap">
<div class="article article-lr">
  <div class="article-main">
    <span class="eyebrow">FAQ Guide</span>
    <h1>{f['full_h1']}</h1>
    <div class="article-meta">
      <img class="author" src="/assets/img/author-avatar.png" alt="Alice Baker">
      <span>By {AUTHOR}</span>
      <span>&middot;</span>
      <span>{f['read']}</span>
    </div>
    <div class="prose">{body_html}</div>
  </div>
  <aside class="article-side">
    {cover_block}
    <div class="toc"><div class="toc-box">
      <h4>On this page</h4>
      {toc_html}
    </div></div>
  </aside>
</div>
</div></section>
''' + advice_form() + '''
</main>'''
    canonical = "/faq/" + slug + "/"
    write("faq/%s/index.html" % slug,
          page(f["seo_title"], f["desc"], body, active="faq",
               crumbs=crumbs, jsonld=ld, keywords=f["keywords"], canonical=canonical))

def video_thumb(v):
    if v.get("cover_img"):
        return (f'<div class="post-thumb post-thumb-cover">'
                f'<img src="{img_ver(v["cover_img"])}" alt="{v["title"]}" loading="lazy">'
                f'<span class="cat">Video</span>'
                f'<span class="dur-badge">{v["duration"]}</span></div>')
    return (f'<div class="post-thumb" style="--c1:{v["c1"]};--c2:{v["c2"]}">'
            f'<span class="cat">Video</span>'
            f'<span class="thumb-emoji">{v["emoji"]}</span>'
            f'<span class="dur-badge">{v["duration"]}</span></div>')


def build_video_index():
    cards = ""
    for v in VIDEOS:
        cards += f'''<article class="post-card">
  {video_thumb(v)}
  <div class="post-body">
    <h3><a href="/video-tutorial/{v['slug']}/">{v['title']}</a></h3>
    <p>{v['desc']}</p>
    <div class="post-meta"><img class="author" src="/assets/img/author-avatar.png" alt="Alice Baker"><span>{AUTHOR}</span></div>
    <a class="read-link" href="/video-tutorial/{v['slug']}/">Watch tutorial <span class="arrow">&rarr;</span></a>
  </div>
</article>'''
    crumbs = [("Home", "/"), ("Video Tutorial", None)]
    ld = ld_breadcrumb(crumbs)
    body = f'''<main>
<section class="page-intro"><div class="wrap">
  <span class="eyebrow">Watch and learn</span>
  <h1>Piano video tutorials</h1>
  <p>Short, focused lessons that show you exactly what to do at the keyboard, without the filler.</p>
</div></section>
<section class="section"><div class="wrap">
  <div class="grid grid-3">{cards}</div>
</div></section>
<div class="section"><div class="cta-band">
  <h2>Prefer to read</h2>
  <p>Every topic also has a written guide on the blog.</p>
  <div class="actions"><a href="/blog/" class="btn btn-primary">Browse the blog</a></div>
</div></div>
</main>'''
    write("video-tutorial/index.html", page("Video Tutorial | Bigloong", "Short, focused piano video tutorials by Bigloong.",
          body, active="video", crumbs=crumbs, jsonld=ld, canonical="/video-tutorial/"))

def related_video_cards(slug, n=3):
    """Recommend n other video tutorials, never the current one. Rotate by the
    current video's position so each page shows a different valid set."""
    others = [x for x in VIDEOS if x["slug"] != slug]
    if not others:
        return ""
    idx = next((i for i, x in enumerate(VIDEOS) if x["slug"] == slug), 0)
    picked = [others[(idx + k) % len(others)] for k in range(min(n, len(others)))]
    cards = ""
    for x in picked:
        cards += f'''<article class="post-card">
  {video_thumb(x)}
  <div class="post-body">
    <h3><a href="/video-tutorial/{x['slug']}/">{x['title']}</a></h3>
    <p>{x['desc']}</p>
    <div class="post-meta"><img class="author" src="/assets/img/author-avatar.png" alt="Alice Baker"><span>{AUTHOR}</span></div>
    <a class="read-link" href="/video-tutorial/{x['slug']}/">Watch tutorial <span class="arrow">&rarr;</span></a>
  </div>
</article>'''
    return cards


def build_video_detail(v):
    slug = v["slug"]
    steps = "".join(f'<li>{s}</li>' for s in v.get("steps", []))
    vdate = v.get("date", "2026-11-19")
    ld_obj = {"@context": "https://schema.org", "@type": "VideoObject",
              "name": v["title"], "description": v["desc"],
              "uploadDate": vdate, "duration": "PT6M",
              "thumbnailUrl": "https://" + SITE + "/assets/css/placeholder.jpg"}
    article_obj = {"@context": "https://schema.org", "@type": "Article",
                   "headline": v["title"], "description": v["desc"],
                   "author": {"@type": "Person", "name": AUTHOR, "image": "https://" + SITE + "/assets/img/author-avatar.png"},
                   "publisher": {"@type": "Organization", "name": "Bigloong"},
                   "datePublished": vdate, "dateModified": vdate,
                   "mainEntityOfPage": "https://" + SITE + "/video-tutorial/" + slug + "/"}
    crumbs = [("Home", "/"), ("Video Tutorial", "/video-tutorial/"), (v["title"], None)]
    ld = ('<script type="application/ld+json">' + json.dumps(article_obj, ensure_ascii=False) + '</script>'
          + '<script type="application/ld+json">' + json.dumps(ld_obj, ensure_ascii=False) + '</script>'
          + ld_breadcrumb(crumbs))
    if v.get("embeds"):
        def yt(e):
            return (f'<iframe src="https://www.youtube.com/embed/{e["id"]}" '
                    f'title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; '
                    f'clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
                    f'allowfullscreen loading="lazy"></iframe>')
        shorts = [e for e in v["embeds"] if e.get("ratio", "9/16") == "9/16"]
        wides = [e for e in v["embeds"] if e.get("ratio") == "16/9"]
        parts = ""
        if shorts:
            cards = ""
            for e in shorts:
                desc = f'<p class="short-desc">{e["desc"]}</p>' if e.get("desc") else ""
                cards += (f'<div class="short-item"><div class="short-frame">{yt(e)}</div>'
                          f'<span class="short-label">{e["label"]}</span>{desc}</div>')
            parts += f'<div class="shorts-row cols-{len(shorts)}">{cards}</div>'
        for e in wides:
            desc = f'<p>{e["desc"]}</p>' if e.get("desc") else ""
            parts += (f'<div class="embed-wide"><div class="wide-frame">{yt(e)}</div>'
                      f'<div class="wide-copy"><h3>{e["label"]}</h3>{desc}</div></div>')
        media = f'<div class="video-embeds">{parts}</div>'
    else:
        media = (f'<div class="video-placeholder" style="background:linear-gradient(145deg,{v["c1"]},{v["c2"]})">'
                 f'<span class="vp-play">&#9654;</span>'
                 f'<span class="vp-label">Video tutorial coming soon</span></div>')
    if v.get("sheet_gallery"):
        sg = v["sheet_gallery"]
        shots = ""
        for p in sg["pages"]:
            shots += (f'<a class="sheet-shot" href="{img_ver(p["img"])}" target="_blank" rel="noopener" '
                      f'aria-label="Open {p["label"]} of the sheet music full size">'
                      f'<img src="{img_ver(p["img"])}" alt="Erika piano sheet music {p["label"]}" loading="lazy">'
                      f'<span class="sheet-shot-label">{p["label"]}</span></a>')
        dl = (f'<a class="sheet-download" href="{sg["pdf"]}" download>'
              f'Download the full PDF sheet music &rarr;</a>') if sg.get("pdf") else ""
        sheet_html = (f'<section class="sheet-gallery" id="sheet-music">'
                      f'<h2>{sg["title"]}</h2>'
                      f'<p>{sg["note"]}</p>'
                      f'<div class="sheet-shots">{shots}</div>'
                      f'{dl}</section>')
    else:
        sheet_html = ""
    prose = f'''<div class="prose">
      <p class="article-lead">{v['desc']}</p>
      <h2 id="steps">What you will learn</h2>
      <ol>{steps}</ol>
      <div class="note"><strong>Tip</strong> Practise one step at a time and only move on when the current one feels easy.</div>
    </div>'''
    media_in_prose = False
    if v.get("body_html"):
        prose_html = v["body_html"]
        if "{{MEDIA}}" in prose_html:
            prose_html = prose_html.replace("{{MEDIA}}", media)
            media_in_prose = True
        prose_html = prose_html.replace("{{SHEET_GALLERY}}", sheet_html)
        prose = f'<div class="prose">{prose_html}</div>'
    if v.get("intro"):
        # Rich layout: intro copy -> video -> sheet music (image + anchored download) -> steps
        sh = v["sheet"]
        intro_block = f'<div class="prose"><p class="article-lead">{v["intro"]}</p></div>'
        sheet_block = f'''<div class="sheet-music">
      <h2 id="sheet-music">Piano sheet music</h2>
      <img class="sheet-preview" src="{sh['img']}" alt="Twinkle Twinkle Little Star piano sheet music preview" loading="lazy">
      <p class="sheet-note">{sh['note']}<a href="{sh['url']}" target="_blank" rel="noopener">{sh['anchor']}</a>.</p>
    </div>'''
        steps_block = f'''<div class="prose">
      <h2 id="steps">What you will learn</h2>
      <ol>{steps}</ol>
      <div class="note"><strong>Tip</strong> Practise one step at a time and only move on when the current one feels easy.</div>
    </div>'''
        content = intro_block + "\n    " + media + "\n    " + sheet_block + "\n    " + steps_block
    else:
        if media_in_prose:
            content = prose
        else:
            content = (prose + "\n    " + media) if v.get("copy_first") else (media + "\n    " + prose)
    body = f'''<main>
<section class="section"><div class="wrap">
<div class="article single-col">
  <div class="article-main">
    <span class="eyebrow">Video Tutorial &middot; {v['duration']}</span>
    <h1>{v['title']}</h1>
    <div class="article-meta"><img class="author" src="/assets/img/author-avatar.png" alt="Alice Baker"><span>By {AUTHOR}</span></div>
    {content}
  </div>
</div>
</div></section>
<section class="section section-soft"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Keep exploring</span><h2>Related Video Tutorials</h2></div>
  <div class="grid grid-3">{related_video_cards(slug)}</div>
</div></section>
</main>'''
    canonical = "/video-tutorial/" + slug + "/"
    seo_title = v.get("seo_title") or (v["title"] + " | Bigloong Video Tutorial")
    write("video-tutorial/%s/index.html" % slug,
          page(seo_title, v["desc"], body, active="video",
               crumbs=crumbs, jsonld=ld, keywords=v.get("keywords", ""), canonical=canonical,
               og_image=v.get("cover_img", "")))

def build_simple(rel, title, intro, sections, active="more", canonical=None, dirname=None):
    body_sections = ""
    for h, paras in sections:
        body_sections += f"<h2>{h}</h2>" + "".join(f"<p>{x}</p>" for x in paras)
    body = f'''<main>
<section class="page-intro"><div class="wrap">
  <span class="eyebrow">Bigloong</span>
  <h1>{title}</h1>
  <p>{intro}</p>
</div></section>
<section class="section"><div class="wrap">
  <div class="prose prose-page">{body_sections}</div>
</div></section>
</main>'''
    label = title
    crumbs = [("Home", "/"), (label, None)]
    out_dir = dirname if dirname else rel
    can = canonical if canonical else "/" + rel + "/"
    write(out_dir + "/index.html", page(title + " | Bigloong", intro, body, active=active,
          crumbs=crumbs, jsonld=ld_breadcrumb(crumbs), canonical=can))

def build_about():
    title = "About Us"
    intro = "Bigloong is a small independent site for people who love the piano."
    sections = [
        ("Our story", ["Bigloong started with a simple idea. Finding a clear piano guide should not take longer than learning the piece itself. What began as notes for friends grew into a collection of practical guides."]),
        ("What we publish", ["We write in depth guides, short video tutorials and quick answers that help you learn and buy with confidence. Every piece is checked against real playing experience and updated when needed."]),
        ("Who writes here", ["Guides are written by " + AUTHOR + " with care for accuracy and readability. We explain our reasoning so you can apply it to your own playing."]),
        ("Get in touch", ["Questions, suggestions or a topic you would like us to cover. Email us at " + EMAIL + " and we will get back to you as soon as we can."]),
    ]
    build_simple("about-us", title, intro, sections, canonical="/about-us/", dirname="about")

def build_privacy():
    title = "Privacy Policy"
    intro = "How Bigloong handles the small amount of information involved in using this site."
    sections = [
        ("Information we collect", ["Bigloong does not require an account and does not ask for personal details to read guides or watch tutorials. If you contact us by email, we receive the message you choose to send."]),
        ("Cookies and analytics", ["We use basic analytics to understand which guides are helpful. This data is aggregated and does not identify you personally."]),
        ("Email and forms", ["If you write to us, your message is handled only to reply to your question. We do not sell or share your email address."]),
        ("Your choices", ["You can browse the entire site without sharing information. For any question about your data, contact us at " + EMAIL + " and we will help."]),
    ]
    build_simple("privacy", title, intro, sections)

def build_terms():
    title = "Terms of Use"
    intro = "The simple rules for using Bigloong guides, videos and content."
    sections = [
        ("Using our content", ["Guides and tutorials on Bigloong are free for personal use. You may share links freely and quote short passages with credit to Bigloong."]),
        ("Republishing", ["Please ask before republishing full guides elsewhere. We are usually happy to help but want to know where our work appears. Write to " + EMAIL + "."]),
        ("Accuracy", ["We aim for accurate guides but instruments and methods vary. If you spot an error, let us know and we will correct it."]),
        ("Liability", ["Bigloong is provided as is. We are not responsible for decisions made using our guides or advice."]),
    ]
    build_simple("terms", title, intro, sections)

def build_contact():
    body = f'''<main>
<section class="page-intro"><div class="wrap">
  <span class="eyebrow">Say hello</span>
  <h1>Contact us</h1>
  <p>Questions, ideas or a guide request. We would love to hear from you.</p>
</div></section>
<section class="section"><div class="wrap">
  <div class="contact-grid">
    <div class="contact-info">
      <span class="eyebrow">Get in touch</span>
      <h2>We are here to help</h2>
      <p style="margin-bottom:30px">Whether you are choosing a piano or want to suggest a topic, send a message and we will get back to you as soon as we can.</p>
      <div class="info-item"><div class="info-ico">&#9993;</div><div><h4>Email</h4><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div></div>
      <div class="info-item"><div class="info-ico">&#128218;</div><div><h4>Guide requests</h4><p>Tell us the topic and what you need help with.</p></div></div>
      <div class="info-item"><div class="info-ico">&#128337;</div><div><h4>Response time</h4><p>Usually within two working days.</p></div></div>
    </div>
    <form class="form-card" id="contactForm">
      <div class="field"><label for="name">Your name</label><input id="name" name="name" type="text" placeholder="Jane Doe" required></div>
      <div class="field"><label for="email">Email address</label><input id="email" name="email" type="email" placeholder="jane@example.com" required></div>
      <div class="field"><label for="subject">Subject</label><input id="subject" name="subject" type="text" placeholder="Guide request"></div>
      <div class="field"><label for="message">Message</label><textarea id="message" name="message" placeholder="How can we help?" required></textarea></div>
      <button type="submit" class="btn btn-primary" style="width:100%">Send message <span>&rarr;</span></button>
      <p style="font-size:.78rem;margin-top:14px;text-align:center">You can also email us directly at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    </form>
  </div>
</div></section>
</main>'''
    crumbs = [("Home", "/"), ("Contact Us", None)]
    write("contact/index.html", page("Contact Us | Bigloong", "Get in touch with Bigloong for guide requests, questions and feedback.",
          body, crumbs=crumbs, jsonld=ld_breadcrumb(crumbs), canonical="/contact-us/"))

def build_metronome():
    slug = "free-online-metronome-for-piano"
    canonical = "/tool/%s/" % slug
    title = "Free Online Metronome for Piano"
    desc = "A free online metronome for piano practice. Set the tempo, time signature and subdivision, tap a beat and keep a steady rhythm with a clear digital click."
    keywords = "online metronome, tempo music, online metronome free, digital metronome, piano metronome, metronome for rhythm, metronome clicker, metronome for piano"
    tempo_rows = [
        ("Larghissimo", "Very broad", "20 - 40"),
        ("Largo", "Broad", "40 - 60"),
        ("Adagio", "At ease", "60 - 80"),
        ("Andante", "Flowing", "76 - 100"),
        ("Moderato", "Moderate", "88 - 112"),
        ("Allegro", "Lively", "112 - 160"),
        ("Presto", "Very fast", "140 - 200"),
    ]
    rows = "".join(
        f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in tempo_rows
    )
    presets = [(56, "Largo"), (72, "Andante"), (100, "Moderato"),
               (128, "Allegro"), (168, "Presto")]
    preset_html = "".join(
        f'<button type="button" class="met-preset" data-bpm="{b}">{label} &middot; {b}</button>'
        for b, label in presets
    )
    beats_opts = "".join(f'<option value="{i}"{" selected" if i==4 else ""}>{i}</option>' for i in range(1, 13))
    # Visual subdivision picker: each option shows a music-note glyph so players
    # can tell the note pattern at a glance (like metronome-online.com).
    _note = '<svg viewBox="{vb}" fill="currentColor" aria-hidden="true">{g}</svg>'
    sub_defs = [
        ("quarter", "1 note", "Quarter &middot; 1 per beat",
         "0 0 40 32", '<ellipse cx="14" cy="23" rx="4" ry="3" transform="rotate(-20 14 23)"/><rect x="17" y="5" width="1.7" height="18"/>'),
        ("eighth", "2 notes", "Eighth &middot; 2 per beat",
         "0 0 40 32", '<ellipse cx="8" cy="23" rx="3.6" ry="2.7" transform="rotate(-20 8 23)"/><ellipse cx="24" cy="23" rx="3.6" ry="2.7" transform="rotate(-20 24 23)"/><rect x="11" y="5" width="1.5" height="18"/><rect x="27" y="5" width="1.5" height="18"/><rect x="11" y="5" width="17.5" height="3"/>'),
        ("triplet", "3 notes", "Triplet &middot; 3 per beat",
         "0 0 40 34", '<text x="20" y="8" font-size="10" text-anchor="middle" font-family="sans-serif">3</text><ellipse cx="5" cy="25" rx="3.4" ry="2.6" transform="rotate(-20 5 25)"/><ellipse cx="18" cy="25" rx="3.4" ry="2.6" transform="rotate(-20 18 25)"/><ellipse cx="31" cy="25" rx="3.4" ry="2.6" transform="rotate(-20 31 25)"/><rect x="8" y="10" width="1.4" height="15"/><rect x="21" y="10" width="1.4" height="15"/><rect x="34" y="10" width="1.4" height="15"/><rect x="8" y="10" width="27" height="3"/>'),
        ("sixteenth", "4 notes", "Sixteenth &middot; 4 per beat",
         "0 0 42 32", '<ellipse cx="5" cy="25" rx="3.4" ry="2.6" transform="rotate(-20 5 25)"/><ellipse cx="14" cy="25" rx="3.4" ry="2.6" transform="rotate(-20 14 25)"/><ellipse cx="23" cy="25" rx="3.4" ry="2.6" transform="rotate(-20 23 25)"/><ellipse cx="32" cy="25" rx="3.4" ry="2.6" transform="rotate(-20 32 25)"/><rect x="8" y="11" width="1.4" height="14"/><rect x="17" y="11" width="1.4" height="14"/><rect x="26" y="11" width="1.4" height="14"/><rect x="35" y="11" width="1.4" height="14"/><rect x="8" y="6" width="28" height="2.6"/><rect x="8" y="10" width="28" height="2.6"/>'),
        ("shuffle", "Swing", "Shuffle / swing",
         "0 0 42 32", '<ellipse cx="10" cy="23" rx="4" ry="3" transform="rotate(-20 10 23)"/><circle cx="18" cy="22" r="1.4"/><ellipse cx="27" cy="23" rx="3.6" ry="2.7" transform="rotate(-20 27 23)"/><rect x="13" y="5" width="1.6" height="18"/><rect x="30" y="5" width="1.5" height="12"/><path d="M30 5 q4 3 0 6" fill="none" stroke="currentColor" stroke-width="1.4"/>'),
    ]
    sub_picker = "".join(
        f'<button type="button" class="met-sub-opt{" active" if v=="quarter" else ""}" data-sub="{v}" '
        f'aria-pressed="{"true" if v=="quarter" else "false"}" title="{lbl}">'
        f'<span class="met-sub-ico">{_note.format(vb=vb, g=g)}</span>'
        f'<span class="met-sub-lbl">{n}</span></button>'
        for v, n, lbl, vb, g in sub_defs
    )
    sound_opts = "".join(
        f'<option value="{v}"{" selected" if v=="click" else ""}>{lbl}</option>'
        for v, lbl in [("click", "Classic click"), ("wood", "Wood block"), ("beep", "Soft beep")]
    )
    faqs = [
        ("How do I use this online metronome?",
         "Press Start, then set a speed in beats per minute (BPM) with the slider or the + and - buttons. Choose how many beats are in a bar, pick a subdivision if you want to hear eighth notes or triplets, and play along. Tap the TAP button several times to let the tool work out a tempo for you."),
        ("What tempo should a beginner piano player use?",
         "Start well below the speed printed on the score. If a piece is marked at 120 BPM, begin around 60 BPM and increase in steps of 10 to 20 only after three clean repeats. Slow practice with a piano metronome builds even fingers far faster than rushing."),
        ("Does this metronome work on my phone?",
         "Yes. This is an online metronome free to use in any modern browser, including Chrome, Safari and Firefox on phones and tablets. For the best result, turn your device volume up and place it near the piano."),
        ("Should I always practise with a metronome?",
         "Not all the time. Use a metronome for rhythm when you are learning a new piece, ironing out a tricky bar or building speed on scales. Once the notes are steady, play without it so you can shape the music freely."),
    ]
    faq_html = "".join(
        f'<div class="faq-item"><button type="button" class="faq-q">{q}<span class="plus">+</span></button>'
        f'<div class="faq-a"><p>{a}</p></div></div>' for q, a in faqs
    )
    body = f'''<main class="met-body">
<section class="page-intro met-hero"><div class="wrap met-hero-grid">
  <div class="met-hero-copy">
    <span class="eyebrow">Practice tool</span>
    <h1>Free Online Metronome for Piano</h1>
    <p class="lede">Keep a steady pulse while you practise. Set any tempo, choose your time signature and let this digital metronome click the beat for you. No sign-up, no download, entirely free.</p>
  </div>
  <div class="met-hero-visual">
    <img src="{img_ver('/assets/img/metronome/metronome-demo.gif')}" alt="The Bigloong online metronome being set to a new tempo and started" width="600" height="420">
  </div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
<div class="met-stage" id="metStage">
<div class="met-toolbar">
  <button type="button" class="met-fullscreen" id="fullscreenBtn" aria-label="Open fullscreen mode">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 3H3v5M16 3h5v5M8 21H3v-5M16 21h5v-5"/></svg>
    <span class="met-fs-label">Open Fullscreen</span>
  </button>
</div>
<div class="met-app" id="metronomeApp">
  <div class="met-screen">
    <span class="met-tempo-name" id="tempoName">Allegretto</span>
    <div class="met-bpm-row">
      <button type="button" class="met-step" id="bpmDown" aria-label="Decrease tempo">&minus;</button>
      <div><input type="text" inputmode="numeric" class="met-bpm" id="bpmNumber" value="100" maxlength="3" aria-label="Tempo in beats per minute, type a number"><span class="met-bpm-unit">BPM</span></div>
      <button type="button" class="met-step" id="bpmUp" aria-label="Increase tempo">+</button>
    </div>
    <div class="met-beats" id="beatDots"></div>
  </div>
  <div class="met-controls">
    <div class="met-actions">
      <button type="button" class="btn met-play" id="playBtn">Start</button>
      <button type="button" class="btn met-tap" id="tapBtn">Tap tempo</button>
    </div>
    <input type="range" class="met-slider" id="bpmRange" min="20" max="260" value="100" aria-label="Tempo in beats per minute">
    <div class="met-presets" id="tempoPresets">{preset_html}</div>
    <div class="met-grid">
      <div class="met-field"><label for="beatsSel">Beats per bar</label><select id="beatsSel">{beats_opts}</select></div>
      <div class="met-field met-field-sub"><label id="subSelLabel">Subdivision</label><div class="met-sub-picker" id="subPicker" role="group" aria-labelledby="subSelLabel">{sub_picker}</div></div>
      <div class="met-field"><label for="soundSel">Click sound</label><select id="soundSel">{sound_opts}</select></div>
      <div class="met-field"><label for="volumeRange">Volume</label><div class="met-vol"><input type="range" id="volumeRange" min="0" max="100" value="70" aria-label="Volume"></div></div>
      <div class="met-field"><label for="timerMin">Practice timer (minutes, optional)</label><input type="number" id="timerMin" min="1" max="180" step="1" placeholder="e.g. 10"></div>
      <div class="met-field"><label>Accent the first beat</label><div class="met-check"><input type="checkbox" id="accentChk" checked><label for="accentChk">Emphasise beat 1 of each bar</label></div></div>
    </div>
    <p class="met-hint">Tip: press Space to start or stop, and T to tap a tempo.</p>
    <p class="met-timer-info" id="timerInfo"></p>
  </div>
</div>
</div>
</div></section>

<section class="section"><div class="wrap"><article class="prose prose-page">
  <span class="eyebrow">Practice guide</span>
  <h2>Why practise with a metronome?</h2>
  <p>A metronome gives you an honest, unchanging pulse to play against. When you learn piano by ear alone, it is easy to rush the easy bars and slow down the hard ones without noticing. A steady click removes that guesswork and shows you exactly where your timing drifts. Used regularly, a piano metronome builds the internal sense of rhythm that makes playing feel relaxed and confident.</p>
  <p>Beginners often worry that a click will make their playing sound mechanical. It can, if you keep it on forever. The point is to use it for a focused stretch of practice, then switch it off and play the phrase musically. Think of it as a training wheel: useful while you are learning balance, removed once you can ride on your own.</p>

  <h2>How to use this piano metronome</h2>
  <p>Set a speed you can control, press Start and play along with the click. The first beat of each bar is accented by default so you can hear where the measure begins. If you are working on rhythm patterns rather than whole bars, add a subdivision such as eighth notes or triplets - the metronome clicker will then mark the smaller beats inside each pulse.</p>
  <p>Use the TAP button when you already have a tempo in mind: tap it a few times at the speed you want and the tool calculates the average for you. The practice timer is handy for short, focused sessions - set five or ten minutes and stop when it is up.</p>

  <h2>Common tempo markings</h2>
  <p>Classical scores describe tempo music with Italian terms instead of numbers. The table below is a quick guide to match a marking to a BPM range on this online metronome.</p>
  <table class="met-tempo-table"><thead><tr><th>Marking</th><th>Meaning</th><th>BPM</th></tr></thead><tbody>{rows}</tbody></table>

  <h2>Frequently asked questions</h2>
  <div class="faq-list">{faq_html}</div>

  <h2>Keep practising</h2>
  <p>Once the click feels comfortable, put it to work on real material. Our <a href="/blog/piano-finger-exercises-for-beginners/">piano finger exercises for beginners</a> and <a href="/blog/how-to-read-sheet-music-piano/">guide to reading sheet music</a> pair well with a metronome. For the bigger picture, see <a href="/blog/how-to-start-learning-piano/">how to start learning piano</a>.</p>
</article></div></section>
</main>
<script src="/assets/js/metronome.js?v={MET_VER}"></script>'''
    crumbs = [("Home", "/"), ("Tools", None), ("Metronome", None)]
    jsonld = ld_breadcrumb(crumbs)
    jsonld += '''<script type="application/ld+json">''' + json.dumps({
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": "Free Online Metronome for Piano",
        "url": "https://" + SITE + canonical,
        "applicationCategory": "UtilitiesApplication",
        "operatingSystem": "Any (web browser)",
        "description": desc,
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "featureList": "Adjustable BPM 20-260 with direct number entry, time signature, note subdivisions, tap tempo, accent, volume, practice timer, visual beat indicator, fullscreen mode"
    }, ensure_ascii=False) + '''</script>'''
    write("tool/" + slug + "/index.html", page(
        title + " | Bigloong", desc, body, crumbs=crumbs, jsonld=jsonld,
        keywords=keywords, canonical=canonical))

def advice_form():
    """Reusable 'send us advice' band. Layout/copy follow a feedback card:
    uppercase labels, textarea, optional email and a Send button. Colours keep
    the site's indigo-to-gold gradient band. Static site -> mailto submit."""
    return '''<div class="section"><div class="advice-band"><div class="advice-card">
  <h2>Tell us what's missing</h2>
  <p class="advice-intro">A guide you wish we wrote, a question we did not answer, or a suggestion to make Bigloong better &mdash; all useful. No sign-in needed, and an email only if you want a reply.</p>
  <form class="advice-form" novalidate>
    <div class="advice-field">
      <label for="adviceMsg">YOUR ADVICE</label>
      <textarea id="adviceMsg" name="message" placeholder="What happened, or what would help?" required></textarea>
    </div>
    <div class="advice-field">
      <label for="adviceEmail">EMAIL &ndash; OPTIONAL</label>
      <input id="adviceEmail" name="email" type="email" placeholder="you@example.com">
    </div>
    <button type="submit" class="btn btn-primary advice-send">Send advice <span>&rarr;</span></button>
    <p class="advice-note">Opens in your email app and goes straight to us. Nothing is stored on this site, and we read every message.</p>
  </form>
</div></div></div>'''

def build_404():
    body = '''<main>
<section class="hero"><div class="staff-lines"></div><div class="wrap">
  <span class="eyebrow">404</span>
  <h1>That page went <span class="grad-text">missing</span></h1>
  <p class="lede">The guide you are looking for may have moved. Try the blog or head back home.</p>
  <div class="hero-actions">
    <a href="/" class="btn btn-primary">Go home</a>
    <a href="/blog/" class="btn btn-ghost">Browse guides</a>
  </div>
</div></section>
</main>'''
    write("404.html", page("Page not found | Bigloong", "The page you requested could not be found.", body))

# 页面首次发布日期（W3C 日期），取自 git 首次入库/上线日，写死后不再随正文修改而变。
# 与网页上显示的发布时间（各条目的 date 字段，可改）完全解耦：改网页日期不影响 sitemap lastmod。
FIRST_PUBLISHED = {
    "/": "2026-11-19", "/blog/": "2026-11-19", "/faq/": "2026-11-19", "/video-tutorial/": "2026-11-19",
    "/about-us/": "2026-11-19", "/privacy/": "2026-11-19", "/contact-us/": "2026-11-19", "/terms/": "2026-11-19",
    # blog
    "/blog/how-to-tune-a-piano-yourself-basic-guide/": "2026-11-22",
    "/blog/music-theory-basics-for-piano/": "2026-11-22",
    "/blog/piano-finger-exercises-for-beginners/": "2026-11-22",
    "/blog/how-to-play-chords-on-piano/": "2026-11-20",
    "/blog/how-much-does-a-piano-cost/": "2026-11-19",
    "/blog/how-to-start-learning-piano/": "2026-11-19",
    "/blog/how-to-improve-piano-finger-speed-and-dexterity/": "2026-11-19",
    "/blog/how-to-read-sheet-music-piano/": "2026-11-19",
    # faq (short)
    "/faq/how-often-should-i-tune-a-piano/": "2026-11-19",
    "/faq/digital-or-acoustic-piano-for-beginners/": "2026-11-19",
    "/faq/how-long-does-it-take-to-learn-piano/": "2026-11-19",
    "/faq/best-age-to-start-piano-lessons/": "2026-11-19",
    "/faq/do-i-need-a-piano-teacher/": "2026-11-19",
    "/faq/what-is-the-80-20-rule-for-piano/": "2026-11-19",
    # faq (article)
    "/faq/is-piano-a-string-instrument/": "2026-11-22",
    "/faq/how-many-keys-on-a-piano/": "2026-11-20",
    # video-tutorial
    "/video-tutorial/piano-posture-for-beginners/": "2026-11-19",
    "/video-tutorial/finding-middle-c-on-piano/": "2026-11-19",
    "/video-tutorial/first-piano-song-tutorial/": "2026-11-19",
    "/video-tutorial/piano-scales-for-beginners/": "2026-11-19",
    "/video-tutorial/how-to-play-twinkle-twinkle-little-star-on-the-piano/": "2026-11-19",
    "/video-tutorial/how-to-play-happy-birthday-on-piano/": "2026-11-22",
    # 2026-11-23 batch
    "/blog/do-you-need-88-keys-on-a-piano/": "2026-11-23",
    "/blog/how-much-do-piano-lessons-cost/": "2026-11-23",
    "/video-tutorial/how-to-play-erika-on-piano/": "2026-12-03",
    # 2026-11-24 batch
    "/faq/are-kawai-pianos-good/": "2026-11-24",
    # 2026-11-25 batch
    "/blog/best-beginner-keyboard/": "2026-11-25",
    "/blog/best-easy-piano-songs-for-beginners/": "2026-11-25",
    "/video-tutorial/how-to-play-runaway-on-piano/": "2026-11-25",
    # 2026-11-26 batch
    "/blog/piano-keyboard-layout/": "2026-11-26",
    "/faq/how-many-keys-are-on-a-piano/": "2026-11-26",
    # 2026-11-27 batch
    "/blog/learn-all-about-the-g-major-piano-scale/": "2026-11-27",
    "/blog/what-is-harmony-in-music/": "2026-11-27",
    "/video-tutorial/how-to-play-on-piano-jingle-bells/": "2026-11-27",
    # 2026-11-29 batch
    "/blog/free-beginner-piano-sheet-music-for-adults/": "2026-11-29",
    "/blog/who-invented-the-piano/": "2026-11-29",
    "/video-tutorial/how-to-play-mary-had-a-little-lamb-on-piano/": "2026-11-29",
    # 2026-11-30 batch
    "/blog/when-was-the-piano-invented/": "2026-11-30",
    "/faq/how-much-do-kawai-upright-pianos-weigh/": "2026-11-30",
    # 2026-11-30 tool
    "/tool/free-online-metronome-for-piano/": "2026-11-30",
    # 2026-12-01 batch
    "/blog/best-piano-app/": "2026-12-01",
    "/blog/how-to-play-easy-songs-on-piano/": "2026-12-01",
    "/video-tutorial/how-to-play-megalovania-on-piano/": "2026-12-01",
    # 2026-12-02 batch
    "/blog/how-to-play-simple-piano-tunes/": "2026-12-02",
    "/video-tutorial/how-to-play-bohemian-rhapsody-on-piano/": "2026-12-02",
}

def _sitemap_priority(u):
    if u == "/":
        return "1.0"
    if u in ("/blog/", "/faq/", "/video-tutorial/"):
        return "0.8"
    if u.startswith(("/blog/", "/faq/", "/video-tutorial/", "/tool/")):
        return "0.6"
    return "0.4"  # about / privacy / contact / terms 等信息页

def build_sitemap():
    urls = ["/", "/blog/", "/faq/", "/video-tutorial/", "/about-us/", "/privacy/", "/contact-us/", "/terms/"]
    urls += ["/blog/%s/" % p["slug"] for p in POSTS]
    urls += ["/faq/%s/" % f["slug"] for f in FAQS]
    urls += ["/faq/%s/" % f["slug"] for f in FAQ_ARTICLES]
    urls += ["/video-tutorial/%s/" % v["slug"] for v in VIDEOS]
    urls += ["/tool/free-online-metronome-for-piano/"]
    entries = "".join(
        f"  <url><loc>https://{SITE}{u}</loc><lastmod>{FIRST_PUBLISHED.get(u, '2026-11-19')}</lastmod>"
        f"<priority>{_sitemap_priority(u)}</priority></url>\n"
        for u in urls
    )
    xml = f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{entries}</urlset>
'''
    write("sitemap.xml", xml)
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: https://{SITE}/sitemap.xml\n")
    # Cloudflare Pages rewrite: keep clean public URLs while files live in short dirs
    write("_redirects", "/about-us/  /about/index.html  200\n/contact-us/  /contact/index.html  200\n")

def build_aliases():
    """Mirror about/ and contact/ into public URL dirs so clean URLs work on any
    static host, not only Cloudflare Pages (whose _redirects is not universal).
    Canonical tags already point at /about-us/ and /contact-us/ so no duplicate
    content issue. The _redirects rules are kept as a bonus for Pages hosts."""
    for src, dst in (("about/index.html", "about-us/index.html"),
                     ("contact/index.html", "contact-us/index.html")):
        sp = os.path.join(ROOT, src)
        if os.path.exists(sp):
            with open(sp, "r", encoding="utf-8") as f:
                write(dst, f.read())

def main():
    build_home()
    build_blog()
    for p in POSTS:
        build_article(p)
    build_faq_index()
    for f in FAQS:
        build_faq_detail(f)
    for f in FAQ_ARTICLES:
        build_faq_article(f)
    build_video_index()
    for v in VIDEOS:
        build_video_detail(v)
    build_about()
    build_privacy()
    build_terms()
    build_contact()
    build_metronome()
    build_404()
    build_sitemap()
    build_aliases()
    print("DONE")

if __name__ == "__main__":
    main()

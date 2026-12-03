# Cantus Christi songs transcribed by hand from the christkirk sheet (layouts the PDF extraction
# can't read: voices with their own words, stanzas printed below the music, two-column pages).
# Transcribed as printed. Read by fix_cc.py.

MANUAL = {}


def add(n, *verses):
    MANUAL[n] = [{'isChorus': v.startswith('CHORUS:'), 'text': v.removeprefix('CHORUS:').strip()} for v in verses]


add('229',
"""Before Thee let my cry come near, O LORD; true to Thy Word, teach me.
Before Thee let my pleading come; True to Thy promise, rescue me.""",
"""Since Thou Thy statutes teachest me, Oh, let my lips Thy praise confess.
Yea, of Thy Word my tongue would sing, For Thy commands are righteousness.""",
"""Be ready with Thy hand to help,
Because Thy precepts are my choice.
I've longed for Thy salvation, LORD,
And in Thy holy law rejoice.""".replace("'", "’"),
"""Oh, let Thine ordinances help;
My soul shall live and praise Thee yet.
A straying sheep, Thy servant, seek,
For Thy commands I ne’er forget.""")

add('435',
"""I know that my Redeemer lives;
What comfort this assurance gives!""",
"""CHORUS:Shout on, pray on, we’re gaining ground—Glory, hallelujah!
The dead is alive and the lost is found—Glory, hallelujah!""",
"""He lives, He lives, who once was dead;
He lives, my everliving Head.""",
"""He lives to bless me with His love, Glory, hallelujah!
He lives to plead for me above, Glory, hallelujah!""",
"""He lives my hungry soul to feed,
He lives to help in time of need.""",
"""He lives, all glory to His name!
He lives, my Savior still the same.""")

add('678',
"""We plow the fields and scatter the good seed on the land,
But it is fed and watered by God’s almighty hand;
He sends the snow in winter, the warmth to swell the grain,
The breezes and the sunshine and soft refreshing rain.""",
"""CHORUS:All good gifts around us are sent from Heav’n above;
Then thank the Lord, O thank the Lord for all His love.""",
"""He only is the Maker of all things near and far,
He paints the wayside flower, He lights the evening star;
The winds and waves obey Him, by Him the birds are fed;
Much more to us, His children, He gives our daily bread.""",
"""We thank Thee then, O Father, for all things bright and good,
The seed time and the harvest, our life, our health, our food.
No gifts have we to offer for all Thy love imparts;
But that which Thou desirest: our humble, thankful hearts.""")

add('271',
"""Praise the Savior, praise Him, for His name is good;
Sing, for it is pleasant, to our glorious God!
All whom He has chosen and redeemed by grace,
Praise His name together, praise Him in this place!""",
"""Great and sov’reign, Jesus rules o’er all above,
Doing as He pleases, sov’reign in His love.
Clouds and seas obey Him, lightning, too, and rain;
He brings forth the winds and sends them back again.""",
"""Egypt’s firstborn fell to God’s redeeming pow’r;
Kings and nations crumbled in redemption’s hour.
He the land of promise to His people gave;
Thus His Kingdom Jesus gives to all He saves.""",
"""Evermore Your name, O Savior, shall endure!
Your renown throughout all ages is secure.
For You have compassion, vindicating all
Those who serve Your name and on Your mercy call.""",
"""Vain the nations serve the idols of their hands;
Mouths and ears they have but cannot understand.
Ev’ry idol vain is, lacking life or breath;
All who serve them like them shall be lost to death.""",
"""Bless the Lord, you people, all who serve the Lord!
Bless Him, you who trust His sov’reign, holy Word!
Bless the Lord from Zion, Him who in it dwells;
Praise Him! Lift your voices, all His glory tell!""",
"""CHORUS:Praise the name of Jesus, you who serve His Word!
Raise your voice and praise our good and glorious Lord!""")

add('536',
"""Ye choirs of new Jerusalem,
Your sweetest notes employ,
The Paschal victory to hymn
In strains of holy joy.""",
"""How Judah’s Lion bursts His chains
And crushed the serpent’s head;
And brought with Him from death’s domains
The long-imprisoned dead.""",
"""From hell’s devouring jaws the prey
Alone our Leader bore;
His ransomed hosts pursue their way
Where He hath gone before.""",
"""Triumphant in His glory now
His sceptre ruleth all,
Earth, Heav’n, and hell before Him bow,
And at His footstool fall.""",
"""While joyful thus His praise we sing,
His mercy we implore,
Within His palace bright to bring
And keep us evermore.""",
"""All glory to the Father be,
All glory to the Son,
All glory, Holy Ghost, to Thee,
While endless ages run. Alleluia!""")

add('592',
"""Lo, God, our God, has come!
To us a Child is born,
To us a Son is giv’n;
Bless, bless the blessed morn,
O happy, lowly, lofty birth,
Now God, our God has come to earth!""",
"""Rejoice! our God has come,
In love and lowliness;
The Son of God has come
The sons of men to bless;
God with us now descends to dwell,
God in our flesh, Immanuel.""",
"""Praise ye the Word made flesh—
True God, true man is He.
Praise ye the Christ of God
To whom all glory be!
Praise ye the Lamb that once was slain!
Praise ye the King that comes to reign!""")

_A = "Alleluia! Alleluia!"
add('S12',
"""O sons and daughters, let us sing!
The King of Heav’n, the glorious King,
O’er death today rose triumphing.""",
"""That Easter morn at break of day,
The faithful women went their way
To seek the tomb where Jesus lay.""",
"""An angel clad in white they see,
Who sat and spake unto the three,
“Your Lord doth go to Galilee.”
""" + _A,
"""That night th’apostles met in fear;
Amidst them came their Lord most dear,
And said, “My peace be on all here.”""",
"""When Thomas first the tidings heard
How they had seen the risen Lord,
He doubted the disciple’s word.""",
"""“My pierced side, O Thomas, see;
My hands, My feet, I show to thee,
Not faithless, but believing be.”""",
"""No longer Thomas then denied;
He saw the feet, the hands, the side.
“Thou art my Lord and God,” he cried.""",
"""How blest are they who have not seen,
And yet whose faith hath constant been;
For they eternal life shall win.
""" + _A,
"""On this most holy day of days,
To God your hearts and voices raise
In laud and jubilee and praise.""")

add('S56',
"""The fear of the Lord Our days will prolong;
In trouble afford A confidence strong;
Will keep us from sinning; Will prosper our ways;
And is the beginning Of wisdom and grace.""",
"""The fear of the Lord Preserves us from death,
Enforces His Word, Enlivens our faith.
It regulates passion; It helps us to quell
The dread of damnation And terrors of Hell.""",
"""The fear of the Lord Is soundness and health;
A treasure well stor’d With Heavenly wealth,
A fence against evil By which we resist
World, flesh, and the devil, And imitate Christ.""",
"""The fear of the Lord
Is clean and approv’d,
Makes Satan abhor’d
And Jesus belov’d.
It conquers by weakness,
Is proof against strife;
A cordial in sickness;
A fountain of life.""",
"""The fear of the Lord
Is lowly and meek;
The happy reward
Of all that Him seek.
They only that fear Him
The truth can discern,
For living so near Him
His secrets they learn.""",
"""The fear of the Lord
His mercy makes dear,
His judgments ador’d,
His righteousness clear.
Without its fresh flavor
In knowledge there’s fault,
In doctrines no favor,
In duties no salt.""",
"""The fear of the Lord
Confirms a good hope:
By this are restor’d
The senses that droop.
The deeper it reaches,
The more the soul thrives.
It gives what it teaches
And guards what it gives.""",
"""The fear of the Lord
Forbids us to yield.
It sharpens our sword;
It strengthens our shield:
Then cry we to Heaven
With one loud accord
That to us be given
The fear of the Lord.""")

_R = """CHORUS:To the testimony and law,
To the Word, to the Word we go.
If they don’t speak this word, they have no light at all,
Bend, break, burn and blow."""
add('S62',
"""Sanctify the Lord, he said,
To the Word, to the Word we go.
Let Him be your fear, let Him be your dread,
Bend, break, burn and blow.""",
_R,
"""A stone of stumbling and rock of offense
To the Word, to the Word we go.
Against this snare there is no defense,
Bend, break, burn and blow.""",
"""Many among them will stumble and fall,
To the Word, to the Word we go.
Bind up the word behind a great wall,
Bend, break, burn and blow.""",
"""So I will wait upon the Lord
To the Word, to the Word we go.
To seek the one who must be adored,
Bend, break, burn and blow.""",
"""Here I am and the children you gave
To the Word, to the Word we go.
A sign that You have promised to save,
Bend, break, burn and blow.""",
"""Shall we go to the wizards that chirp?
To the Word, to the Word we go.
The words of the prophets they want to usurp,
Bend, break, burn and blow.""",
"""If they do not feed on His Word,
To the Word, to the Word we go.
They shall hunger and thirst, and die unheard,
Bend, break, burn and blow.""",
"""All they will see is trouble and dark,
To the Word, to the Word we go.
Their anguish great, their troubles are stark,
Bend break, burn and blow.""")

# Handoutb: the sheet itself prints stanza 1's last line without its final word ("Earth's joyful
# eyes have" — the note under "rise" in stanza 2 has no stanza-1 syllable). Kept as printed.
add('Handoutb',
"""The LORD, the only God, is great,
And greatly to be praised
In Zion on whose happy mount
His sacred throne is raised—
Fair Zion, on whose beauteous heights
Earth’s joyful eyes have""",
"""On her north side th’Almighty King’s
Imperial city lies.
He dwells in her, and she to Him
For refuge safely flies,
When earthly rulers plot, and kings
Rebelliously arise.""",
"""They view her walls with grief and fear.
Struck down with awe, they flee.
Like women struck with sudden pangs
Of birth’s sharp agony,
Or ships struck by a strong east wind
That break up in the sea.""",
"""In Zion we have seen performed
A work that was foretold;
A pledge that God, for times to come,
His city will uphold,
And there the mighty LORD of hosts
Will ever be extolled.""",
"""We ponder in Thy temple, God,
Whose kindness never ends.
According to Thy sov’reign name,
Thy praise through earth extends;
Thy pow’rful arm, as justice guides,
Chastises or defends.""",
"""Let Zion’s mount with joy resound,
Her daughters all be taught
To sing glad songs, rejoicing in
The judgments Thou hast wrought
In casting down Thine enemies
And bringing them to naught.""",
"""Go compass Zion, count the tow’rs,
Of God’s great citadel.
Her forts and palaces survey;
Observe their order well
That, with assurance, to your heirs
This wonder you may tell.""",
"""This God is ours, and will be ours,
Whilst we in Him confide;
And He will keep us as His own
As long as we abide.
Till death, He is our sure defense,
Our refuge and our guide.""")

# 713 / S2: the PDFs use an unmapped font for some letters, so the text dump held "(cid:80)" codes.
add('713',
"""He which soweth sparingly shall reap also sparingly:
and he which soweth bountifully shall reap also bountifully,
bountifully, bountifully.""",
"""Offertory:
Every man according as he purposeth in his heart, so let him give;
not grudgingly, or of necessity: for God loveth a cheerful giver.""")

add('S2',
"""Cantor: Christian, what do you believe?""",
"""I believe in God the Father Almighty, Maker of heav’n and earth.
And in Jesus Christ, His only begotten Son, our Lord.
He was conceived by the Holy Ghost, and born of the virgin Mary.
He suffered under Pontius Pilate; was crucified, died, and was buried.
He descended into Hades. On the third day He rose again from the dead,
ascended into Heaven, and sits at the right hand of God the Father Almighty;
from thence He shall come to judge the living and the dead.
I believe in the Holy Ghost, the holy cath’lic church, the communion of saints,
the forgiveness of sins, the resurrection of the body and the life everlasting. Amen.""")

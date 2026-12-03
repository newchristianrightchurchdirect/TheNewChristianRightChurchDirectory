# Sacred Harp 1991 repairs, transcribed from the sheet JPEGs (OCR of public/hymnal-media/sh-sheet/<n>.1.jpg,
# image-checked where OCR was ambiguous). Each value: (title/firstLine, [stanzas]); stanza lines joined by \n.
FIX = {}
def add(n, first, *stanzas, title=None):
    # A stanza starting 'CHORUS:' is stored with isChorus=True, where it sits in the list.
    FIX[n] = dict(title=title or first, firstLine=first, verses=[
        {'isChorus': s.startswith('CHORUS:'), 'text': s.replace('CHORUS:', '', 1).strip(chr(10))} for s in stanzas])

add('411', 'Come, let us raise our voices high',
"""Come, let us raise our voices high,
And form a sacred song,
To Him who rules the earth and sky,
And does our days prolong.
Who thru the night gave us to rest,
This morning cheered our eyes;
And with the thousands of the blest,
In health made us to rise.""",
"""Early to God we'll send our prayer,
Make haste to pray and praise,
That He may make our good His care,
And guide us all our days.
And when the night of death comes on,
And we shall end our days;
May His rich grace the theme prolong,
Of His eternal praise.""")

add('372', 'My soul, be on thy guard',
"""My soul, be on thy guard,
Ten thousand foes arise;
The hosts of sin are pressing hard
To draw thee from the skies.
O watch and fight and pray;
The battle ne'er give o'er;
Renew it boldly every day,
And help divine implore.""",
"""Ne'er think the vict'ry won,
Nor lay thine armor down;
Thy arduous work will not be done
Till thou obtain thy crown.
Fight on, my soul, till death
Shall bring thee to thy God;
He'll take thee, at thy parting breath,
To His divine abode.""")

add('531', 'Dear Lord, forgive my sins, I pray',
"""Dear Lord, forgive my sins, I pray,
And lead me in the narrow way,
O Lord, give me strength day by day.
Have mercy, Lord, for this I pray.""")

add('384', 'Oh, when will the period appear',
"""Oh, when will the period appear,
When I shall unite in your song?
I'm weary of lingering here,
And I to your Savior belong.
I'm fettered and chained up in clay,
I struggle and pant to be free;
I long to be soaring away,
My God and my Savior to see.""")

add('521', 'Our cheerful voices let us raise',
"""Our cheerful voices let us raise,
And sing a parting song;
Although I'm with you now, my friends,
I can't be with you long.
For I must go and leave you all;
It fills my heart with pain;
Although we part, perhaps in tears,
I hope we'll meet again.""")

add('432', "Grace, 'tis a most delightful theme",
"""Grace, 'tis a most delightful theme,
'Tis grace that rescues guilty man,
'Tis grace divine, all conquering, free,
Or it had never rescued me.""")

add('311', 'Come, sound His praise abroad',
"""Come, sound His praise abroad,
And hymns of glory sing;
Jehovah is the sov'reign Lord,
The universal King.
Hallelujah, hallelujah, hallelujah,
Hallelujah, hallelujah, Praise ye the Lord!""")

# 358 runs onto page 359 ("Murillo's Lesson. Concluded."); both pages read.
add('358', "As down a lone valley with cedars o'erspread",
"""As down a lone valley with cedars o'erspread,
From war's dread confusion I pensively strayed,
The gloom from the face of fair heaven retired;
The winds hushed their murmurs, the thunders expired;
Perfumes as of Eden flowed sweetly along,
A voice as of angels enchantingly sung,
Columbia, Columbia, to glory arise,
The queen of the world and the child of the skies!""",
"""Fair science her gate to thy sons shall unbar,
And the east see thy morn hide the beams of her star;
New bards and new sages unrivaled shall soar
To fame unextinguished when time is no more;
To thee, the last refuge of virtue designed,
Shall fly from all nations the best of mankind;
There grateful to heaven, with transport shall bring
To Jesus, the Author of nations, will sing.""")

add('404', 'Youth, like the spring, will soon be gone',
"""Youth, like the spring, will soon be gone,
By fleeting Time or conqu'ring Death,
Your morning sun may set at noon,
And leave you ever in the dark.
Your sparkling eyes and glowing cheeks,
Must wither like the blasted rose.
The coffin, earth and winding sheet,
Will soon your active limbs enclose.""",
"""Ye heedless ones that wildly stroll,
The grave will soon become your bed,
Where silence reigns and vapors roll
In solemn darkness 'round your head.
Your friends will pass the lonesome place,
And with a sigh move slowly on.
Still gazing on the spires of grass,
With which your graves are overgrown.""",
"""Ye blooming youth, this is the state
Of all who do free grace refuse,
And soon with you 'twill be too late
The way of life and Christ to choose.
Come, lay your carnal weapons by,
No longer fight against your God;
But with the gospel now comply,
And heav'n shall be your great reward.""")

# 158: the book abridges Heber ("But wide arms", "But sunshine") — transcribed as printed.
add('158', 'Thou art gone to the grave, but we will not deplore thee',
"""Thou art gone to the grave, but we will not deplore thee,
Tho' sorrows and darkness encompass the tomb;
The Savior has passed thro' its portals before thee,
And the lamp of His love is thy guide thro' the gloom.""",
"""Thou art gone to the grave, we no longer behold thee,
Nor tread the rough paths of the world by thy side;
But wide arms of mercy are spread to enfold thee,
And all sinners may hope, since the Savior hath died.""",
"""Thou art gone to the grave, and thy cradle's forsaken,
With us thy fond spirit did not tarry long,
But sunshine of heaven beamed bright on thy waking,
And the sound thou didst hear was the seraphim's song.""",
"""Thou art gone to the grave, but 'twere wrong to deplore thee,
When God was thy ransom, and guardian and guide;
He gave thee, and took thee, and soon will restore thee,
Where death hath no sting, since the Savior hath died.""")

# 292: the book prints "death's anxious chain" (Wesley wrote "envious") — kept as printed.
add('292', 'Behold the Savior of mankind',
"""Behold the Savior of mankind
Nailed to the shameful tree!
How vast the love that Him inclined
To bleed and die for thee!
Hark, how He groans! while nature shakes,
And earth's strong pillars bend!
The temple's veil in sunder breaks,
The solid marbles rend.""",
"""'Tis done! the precious ransom's paid!
Receive my soul, He cries:
See where He bows His sacred head!
He bows His head and dies.
But soon He'll break death's anxious chain,
And in full glory shine!
O Lamb of God, was ever pain,
Was ever love like Thine?""")

# 295: ODEM (First), lower half of the page (upper half is ROCKY ROAD concluded).
add('295', "Let ev'ry mortal ear attend",
"""Let ev'ry mortal ear attend,
And ev'ry heart rejoice;
The trumpet of the Gospel sounds,
With an inviting voice.""",
"""Eternal wisdom has prepared
A soul-reviving feast;
And bids your longing appetites
The rich provisions taste.""",
"""Ho! ye that pant for living streams,
And pine away and die;
Here you may quench your raging thirst
With springs that never dry.""")

add('170', 'Oh! may I worthy prove to see',
"""Oh! may I worthy prove to see
The saints in full prosperity,
Then my troubles will be over.
To see the bride, the glitt'ring bride,
Close seated by my Savior's side.
Then my troubles will be over.""",
"""CHORUS:I never shall forget the day
When Jesus washed my sins away,
And then my troubles will be over,
Will be over, will be over,
And rejoicing,
And then my troubles will be over.""",
"""I'll praise Him while He gives me breath,
I hope to praise Him after death.
Then my troubles will be over.
I hope to praise Him when I die,
And shout salvation as I fly!
Then my troubles will be over.""",
"""I soon shall pass the vale of death,
And in His arms resign my breath,
Then my troubles will be over.
O then my happy soul shall tell
My Jesus has done all things well,
Then my troubles will be over.""")

add('167', 'Pray, brethren, pray, the prayer of faith availeth',
"""Pray, brethren, pray, the prayer of faith availeth;
Pray, brethren, pray, on God your spirit stay.""",
"""CHORUS:A few more days of sorrow, and the Lord will call us home,
To walk the golden streets of the new Jerusalem.""",
"""Sing, brethren, sing, rejoice with joy and gladness;
Sing, brethren, sing, your songs of triumph bring.""",
"""Rise, brethren, rise, your souls by faith ascending;
Rise, brethren, rise, your home is in the skies.""")

add('498', 'Oh, Resurrection Day!',
"""Oh, Resurrection Day!
When Christ the Savior comes some morning fair,
The grave will open wide
And saints will rise to meet Him in the air.
Oh! May we meet in Heav'n
To sing the praises of our Lord and King.""")

# 302: LOGAN runs onto page 303 ("Logan. Concluded."); the second section is one shared text.
add('302', 'The day is past and gone',
"""The day is past and gone,
The evening shades appear;
O may we all remember well
The night of death draws near;""",
"""Lord, keep us safe this night,
Secure from all our fears;
May angels guard us while we sleep,
Till morning light appears;""",
"""CHORUS:And when our days are past,
And we from time remove,
O may we in Thy bosom rest,
The bosom of Thy love,
So death will soon disrobe us all
Of what we here possess.""")

add('340', 'Wonderful things of men are said',
"""Wonderful things of men are said
When they have passed away;
Flowers adorn the narrow bed
Over the lifeless clay.""",
"""CHORUS:Give me the roses while I live,
Something to cheer me on;
Useless the flowers you may give
After the soul is gone.""",
"""Life is the time for words of praise,
Hands clasp with friendly smile,
Blessings to cheer a pilgrim's days,
Are always well worthwhile.""")

add('328', 'Oh, for a heart to praise my God',
"""Oh, for a heart to praise my God,
A heart from sin set free;
A heart that's sprinkled with His blood,
So freely shed for me.
Oh, for a heart submissive, meek,
My great Redeemer's throne;
Where only Christ is heard to speak,
Where Jesus reigns alone.""",
"""Oh, for an humble, contrite heart,
Believing, true and clean,
Which neither life nor death can part
From Him that dwells within.
A heart in ev'ry thought renewed,
And full of love divine;
Perfect, and right, and pure, and good,
A copy, Lord, of Thine.""")

add('396', 'Oh, could I speak the matchless worth',
"""Oh, could I speak the matchless worth,
Oh, could I sound the glories forth,
Which in my Savior shine,
I'd soar and touch the heav'nly strings,
And vie with Gabriel while he sings
In notes almost divine.""",
"""Well, the delightful day will come,
When my dear Lord will take me home,
And I shall see His face;
Then with my Savior, Brother, Friend,
A blest eternity I'll spend,
Triumphant in His grace.""")

# 420: BISHOP, lower half of the page (upper half is MELANCHOLY DAY concluded).
add('420', "Our Father's gone to that bright land",
"""Our Father's gone to that bright land,
He dwells with Christ, the King;
And with the saints of old doth stand,
While all the angels sing.""",
"""Around dear Mother's bed we stood
And watched her dying face;
While Jesus bade her spirit come
And take a heav'nly place.""",
"""Their forms on earth no more we see,
They're hidden from our view;
Their mem'ries linger still with me,
As noble, good and true.""",
"""Could we but stand and view that goal,
'Twould dry our briny tears;
True love and joy there to behold,
Would banish all our fears.""")

add('510', 'Holy Spirit, faithful guide',
"""Holy Spirit, faithful guide,
Ever near the Christian's side;
Gently lead us by the hand,
Pilgrims in a barren land;""",
"""CHORUS:Weary souls fore'er rejoice
While they hear that sweetest voice,
Whisper softly, "Follow me,
I'll guide thee home.\"""",
"""Ever present, truest friend,
Ever near Thine aid to lend,
Leave us not to doubt and fear,
Groping on in darkness drear;""")

add('179', 'I find myself placed in a state of probation',
"""I find myself placed in a state of probation,
Which God has commanded us well to improve,
And I am resolved to regard all His precepts,
And on in the way of obedience to move.
I know I must go through great tribulation,
And many sore conflicts on every hand;
But grace will support and comfort my spirit,
And I shall be able forever to stand.""",
"""I'm called to contend with the powers of darkness,
And many sore conflicts I have to pass through.
O Jesus, be with me in every battle,
And help me my enemies all to subdue.
If Thou, gracious Lord, will only be with me,
To aid and direct me, then all will be right;
Apollyon, with all his powerful forces,
In Thy name and Thy strength shall soon put to flight.""")

add('162', 'Hark! from the tomb a doleful sound',
"""Hark! from the tomb a doleful sound,
Mine ears, attend the cry,
Ye living men, come view the ground
Where you must shortly lie.""",
"""Princes, this clay must be your bed,
In spite of all your tow'rs;
The tall, the wise, the rev'rend head,
Must lie as low as ours.""",
"""Great God! is this our certain doom?
And are we still secure?
Still walking downward to the tomb,
And yet prepared no more!""")

add('140', 'Hail, solitude, thou gentle queen',
"""Hail, solitude, thou gentle queen,
Of modest air and brow serene!
'Tis thou inspires the poet's theme,
Wrapped in sweet vision's airy dream.""",
"""With Thee the charms of life shall last,
E'en when the rosy bloom is past.
When slowly pacing time shall spread
Thy silver blossom o'er my head,
No more with this vain world perplexed,
Thou shalt prepare me for the next.""")

add('376', 'Ye souls who are bound unto Canaan',
"""Ye souls who are bound unto Canaan,
Come join in and help me to sing
The praises of my loving Jesus,
My Prophet, my Priest, and my King.
His name is most sweetly melodious,
'Twill help you most swiftly to move,
While Jesus Himself is the leader,
We're bound by the cords of His love.""")

add('182', "Let ev'ry creature join",
"""Let ev'ry creature join
To praise th'eternal God;
Ye heav'nly hosts, the song begin,
And sound His name abroad.""",
"""Thou sun with golden beams,
And moon with paler rays;
Ye starry lights, ye twinkling flames,
Shine to your Maker's praise.""")

add('143', "While Thee I seek, protecting Pow'r",
"""While Thee I seek, protecting Pow'r,
Be my vain wishes stilled,
And may this consecrated hour
With better hopes be filled.
Thy love the pow'r of tho't bestowed,
To Thee my tho'ts would soar;
Thy mercy o'er my life has flowed,
That mercy I adore.""",
"""In each event of life, how clear
Thy ruling hand I see!
Each blessing to my soul more dear,
Because conferred by Thee.
In ev'ry joy that crowns my days,
In ev'ry pain I bear,
My heart shall find delight in praise,
Or seek relief in prayer.""",
"""When gladness wings my favored hour,
Thy love my thoughts shall fill;
Resigned when storms of sorrow lower,
My soul shall meet Thy will.
My lifted eye, without a tear,
The gath'ring storm shall see;
My steadfast heart shall know no fear,
That heart shall rest on Thee.""")

add('339', "Shed not a tear o'er your friend's early bier",
"""Shed not a tear o'er your friend's early bier,
When I am gone, when I am gone;
Smile when the slow tolling bell you shall hear,
When I am gone, when I am gone.
Weep not for me as you stand 'round my grave,
Think who has died His beloved to save,
Think of the crown all the ransomed shall wear,
When I am gone, I am gone.""",
"""Plant you a rose that shall bloom o'er my grave,
When I am gone, when I am gone;
Sing a sweet song such as angels may have,
When I am gone, when I am gone.
Praise ye the Lord that I'm freed from all care,
Pray ye the Lord that my joys ye shall share,
Look up on high and believe that I'm there,
When I am gone, I am gone.""")

add('371', "Come, Holy Spirit, heav'nly Dove",
"""Come, Holy Spirit, heav'nly Dove,
With all Thy quick'ning pow'rs,
Kindle a flame of sacred love
In these cold hearts of ours.""",
"""Come, Holy Spirit, heav'nly Dove,
With all Thy quick'ning pow'rs,
Come, shed abroad a Savior's love,
And that shall kindle ours.""")

add('422', 'Oh, for a heart to praise my God',
"""Oh, for a heart to praise my God,
A heart from sin set free,
A heart made clean by Thy rich blood,
So freely shed for me.""")

add('322', "The glorious plan of man's redemption",
"""The glorious plan of man's redemption,
By the Son of God was wrought,
To save the lost and ruined nation,
So to heav'n we might be brought,""",
"""CHORUS:Glory, honor, and salvation,
To the Lamb, who once was slain;
Sound His praise through ev'ry nation,
May it never cease again.""",
"""His precious blood to save us streamed,
Lo! He sends salvation free,
And now the poor by Him redeemed,
Find both life and liberty.""",
"""And now, dear friends, what more is wanted,
Than what is already done,
Christ has to Himself sinners granted,
Will you then to ruin run?""")

add('429', 'Peace, troubled soul, thou need not fear',
"""Peace, troubled soul, thou need not fear,
Thy Great Provider still is near,
Jesus says He will be with us to the end.""",
"""CHORUS:And He has been with us, And He yet is with us,
And He's promised to be with us to the end.""",
"""Who fed thee last, will feed thee still,
Be calm and sink into His will,
Jesus says He will be with us to the end.""",
"""The Lord, who built the earth and sky,
In mercy stoops to hear thy cry,
Jesus says He will be with us to the end.""",
"""His promise all may freely claim,
Ask, and receive in Jesus' name,
Jesus says He will be with us to the end.""")

add('431', 'Ere mountains reared their forms sublime',
"""Ere mountains reared their forms sublime,
Or heav'n and earth in order stood,
Before the birth of ancient times,
From everlasting, Thou art God.""")

# 367: the second-section half-lines are assigned to stanzas by rhyme (needs/leads, rely/supply; plea/free, call/all).
add('367', 'Awake, dear brother, sister, friend',
"""Awake, dear brother, sister, friend,
Get ready for the call
That soon or late is sure to come,
Alike to one and all.
Our Shepherd will supply our needs,
If on Him we rely;
And on to victory He leads,
When we the arms supply.""",
"""'Mid storms of doubt, in grief or woe,
While Satan's hosts surround,
Renew your zeal and onward go
To Him where joy is found.
Our Shepherd hears each humble plea,
He heeds each earnest call;
And grants salvation full and free,
For He is Lord of all.""")

add('450', 'Gently glides the stream of life',
"""Gently glides the stream of life,
Oft along the flow'ry vale,
Or impetuous down the cliff,
Rushing roars when storms assail.""",
"""Life's an ever varied flood,
Always rolling to its sea,
Slow, or quick, or mild, or rude,
Tending to eternity.""")

add('298', 'What shall I render to my God',
"""What shall I render to my God
For all His kindness shown?
My feet shall visit Thine abode,
My songs address Thy throne.""")

add('318', 'We thank the Lord of heav\'n and earth',
"""We thank the Lord of heav'n and earth,
Who hath preserved us from our birth,
For present joys, for blessings past,
And for the hope of heav'n at last.""",
"""How shall we half our task fulfill?
We thank Thee for Thy mind and will,
For present joys, for blessings past,
And for the hope of heav'n at last.""",
"""Redeemed us oft from death and dread,
And with Thy gifts our table spread,
For present joys, for blessings past,
And for the hope of heav'n at last.""")

# 189: MONTGOMERY, lower half of p. 189, concluded on p. 190 (restored 2026-11-26).
add('189', 'Early, my God, without delay',
"""Early, my God, without delay,
I haste to seek Thy face;
My thirsty spirit faints away
Without Thy cheering grace;
So pilgrims on the scorching sand,
Beneath a burning sky,
Long for a cooling stream at hand,
And they must drink or die.""")

add('178', 'Now shall my inward joys arise',
"""Now shall my inward joys arise,
And burst into a song;
Almighty love inspires my heart,
And pleasure tunes my tongue.""",
"""God, on His thirsty Zion's hill
Some mercy drops has thrown,
And solemn oaths have bound His love
To show'r salvation down.""",
"""Why do we then indulge our fears,
Suspicions and complaints?
Is He a God, and shall His grace
Grow weary of His saints?""")

add('293', 'When I can read my title clear',
"""When I can read my title clear
To mansions in the skies,
I'll bid farewell to ev'ry fear,
And wipe my weeping eyes.
Should earth against my soul engage,
And fiery darts be hurled,
Then I can smile at Satan's rage,
And face a frowning world.""",
"""There I shall bathe my weary soul
In seas of heav'nly rest,
And not a wave of trouble roll
Across my peaceful breast.
When we've been there ten thousand years,
Bright shining as the sun,
We've no less days to sing God's praise
Than when we first begun.""")

add('444', 'Oh, if my Lord would come and meet',
"""Oh, if my Lord would come and meet,
My soul should stretch her wings in haste,
Fly fearless through death's iron gate,
Nor feel the terrors as she passed.
Jesus can make a dying bed
Feel soft as downy pillows are,
While on His breast I lean my head,
And breathe my life out sweetly there.""")

# 530 concludes at the top of page 531 ("A Glad New Song. Concluded.").
add('530', "I've learned to sing a glad, new song",
"""I've learned to sing a glad, new song
Of praise unto our King!
And now with ransomed pow'rs His praises
I will sing.
I've learned to sing the song of peace,
'Tis sweeter ev'ry day,
Since Jesus calmed my troubled soul,
And bore my sins away.""",
"""I've learned to sing the song of joy,
My cup is running o'er
With blessings full of peace and love,
And still there's more and more.
Soon I shall sing the glad, new song
Of Moses and the Lamb,
With all the sainted hosts above,
Before the great I Am.""")

add('66', 'There is a land of pure delight',
"""There is a land of pure delight,
Where saints immortal reign,
Infinite day excludes the night,
And pleasures banish pain.
Sweet fields beyond the swelling flood
Stand dressed in living green,
So to the Jews old Canaan stood,
While Jordan rolled between.""",
"""O could we make our doubts remove,
Those gloomy doubts that rise,
And see the Canaan that we love
With unbeclouded eyes.
Could we but climb where Moses stood,
And view the landscape o'er,
Not Jordan's stream, nor death's cold flood
Should fright us from the shore.""")

add('454', 'The road to glory seems so long',
"""The road to glory seems so long,
And sorrows often take my song.
I'm going to a better land,
I'm going to a better land.""",
"""CHORUS:I'm going to a better land,
Where troubles are unknown,
All sorrow will be gone,
We'll sing around the throne in sweet accord,
Adoring Jesus, our dear Lord.""",
"""From Jesus' side I will not stray,
I know He'll guide me all the way.
I'm going to a better land,
I'm going to a better land.""",
"""I know it is not very far,
To heaven where my treasures are.
I'm going to a better land,
I'm going to a better land.""")

# 235: LONG SOUGHT HOME, lower half of the page (upper half is REVERENTIAL ANTHEM concluded).
add('235', 'Jerusalem! my happy home!',
"""Jerusalem! my happy home!
Oh, how I long for thee!
When will my sorrows have an end?
Thy joys when shall I see?""",
"""CHORUS:Home, sweet home, my long-sought home,
My home in heav'n above.""",
"""Thy walls are all of precious stones,
Most glorious to behold!
Thy gates are richly set with pearl,
Thy streets are paved with gold.""",
"""My friends, I bid you all adieu;
I leave you in God's care;
And if I here no more see you,
Go on; I'll meet you there.""")

# 317: JACKSON, lower half of the page (upper half is NEW HOPE concluded).
add('317', 'I am a stranger here below',
"""I am a stranger here below,
And what I am is hard to know;
I am so vile, so prone to sin,
I fear that I'm not born again.""",
"""When I experience call to mind,
My understanding is so blind,
All feeling sense seems to be gone,
Which makes me think that I am wrong.""",
"""I find myself out of the way,
My thoughts are often gone astray,
Like one alone I seem to be,
Oh, is there anyone like me?""")

# 435: SACRED REST, lower part of the page (upper part is FILLMORE concluded). Book: "care shall fill" (Watts: "cares shall seize").
add('435', 'Sweet is the day of sacred rest',
"""Sweet is the day of sacred rest,
No mortal care shall fill my breast;
Oh, may my heart in tune be found,
Like David's harp of solemn sound.""")

add('412', 'Wake, O my soul, and hail the morn',
"""Wake, O my soul, and hail the morn,
For unto us a Savior's born;
See how the angels wing their way
To usher in the glo'rous day.""",
"""CHORUS:Glory, glory, let us sing,
While heav'n and earth His praises ring,
Hosanna, Hosanna, Hosanna to the Lamb of God.""",
"""Hark! what sweet music, what a song,
Sounds from the bright celestial throng;
Sweet song, whose melting sounds impart
Joy to each raptured list'ning heart.""",
"""Come, join the angels in the sky,
Glory to God who reigns on high;
Let peace and love on earth abound,
While time revolves and years roll round.""")

add('187', 'God, my supporter, and my hope',
"""God, my supporter, and my hope,
My help forever near,
Thine arm of mercy held me up
When sinking in despair.""",
"""But to draw near to Thee, my God,
Shall be my sweet employ;
My tongue shall sound Thy works abroad,
And tell the world my joy.""")

# 488 concludes at the top of page 489 ("As We Go On. Concluded.").
add('488', 'Now, let our works and virtue show',
"""Now, let our works and virtue show,
To prove our faith as on we go,
Religion bears our spirits up,
While we expect that blessed hope.
We get the blessings of the Lord,
And we expect the great reward.
Most precious is Thy love, O Lord,
It guides us as we go along
To join that great celestial band,
To sing Thy praise forevermore.""")

# 294: ROCKY ROAD; the "My soul shall ascend" section is on page 295 ("Rocky Road. Concluded.", D.C.).
add('294', "I'm enlisted on the road",
"""I'm enlisted on the road,
I'm almost done traveling,
Enlisted on the road,
I'm almost done traveling,
I'm bound to go where Jesus is.
My soul shall ascend where Jesus is,
To enjoy the peaceful home of rest,
I'm bound to go where Jesus is,
And be there forever blest.""",
"""CHORUS:It's a mighty rocky road,
I'm almost done traveling,
A mighty rocky road,
I'm almost done traveling,
I'm bound to go where Jesus is.""",
"""I've a Father on the road,
He's almost done traveling,
A Father on the road,
He's almost done traveling,
He's bound to go where Jesus is.
His soul shall ascend where Jesus is,
To enjoy the peaceful home of rest,
He's bound to go where Jesus is,
And be there forever blest.""")

add('441', 'Hark, the glad sound! the Savior comes',
"""Hark, the glad sound! the Savior comes,
The Savior promised long:
Let ev'ry heart prepare a throne,
And ev'ry voice a song.""",
"""He comes, the pris'ner to release,
In Satan's bondage held;
The gates of brass before Him burst,
The iron fetters yield.""")

add('283', 'Come, let us join with one accord',
"""Come, let us join with one accord,
In hymns around the throne:
This is the day our risen Lord
Hath made and called His own.""",
"""CHORUS:Then let us in His name sing on,
And hasten that great day
When our Redeemer shall come down,
And shadows pass away.""",
"""This is the day which God hath blest,
The brightest of the sev'n:
A type of everlasting rest,
That saints enjoy in heav'n.""")

# 303: HEAVENLY LAND, lower half of the page (upper half is LOGAN concluded).
add('303', 'There is a land of pure delight',
"""There is a land of pure delight,
Where saints immortal reign.
Infinite day excludes the night,
And pleasures banish pain.""",
"""There everlasting springs abide,
And never with'ring flow'rs.
Death, like a narrow sea, divides
This heav'nly land from ours.""")

add('344', "'Tis by Thy strength the mountains stand",
"""'Tis by Thy strength the mountains stand,
God of eternal pow'r!
The sea grows calm at Thy command,
And tempests cease to roar.""",
"""The thirsty ridges drink their fill,
And ranks of corn appear;
Thy ways abound with blessings still,
Thy goodness crowns the year.""")

add('218', 'There is a house not made with hands',
"""There is a house not made with hands,
Eternal, and on high;
And here my spirit, waiting, stands
Till God shall bid it fly.""")

add('474', 'Unshaken as the sacred hill',
"""Unshaken as the sacred hill,
And firm as mountains be,
Firm as a rock the soul shall rest
That leans, O Lord, on Thee.""",
"""Not walls or hills could guard so well
Old Salem's happy ground,
As those eternal arms of love
That ev'ry saint surround.""")

add('268', 'David, the king, was grieved and moved',
"""David, the king, was grieved and moved,
He went to his chamber, his chamber, and wept;
And as he went he wept, and said,
O my son! O my son!
Would to God I had died
For thee, O Absalom, my son, my son!""")

add('279', 'Ye little flock whom Jesus feeds',
"""Ye little flock whom Jesus feeds,
Dismiss your anxious fears;
Look to the Shepherd of your souls,
And smile away your tears.
Tho' wolves and lions prowl around,
His staff is your defense;
'Mid sands and rocks your Shepherd's voice
Calls streams and pastures thence.""",
"""Your Father will a kingdom give,
And give it with delight;
His feeblest child His love shall call
To triumph in His sight.
A house of many mansions where
His love will banish grief,
To sit with joy at God's own throne,
And know eternal peace.""")

add('505', 'Come on, my friends, and go with me',
"""Come on, my friends, and go with me,
For I am on my journey home,
My Savior welcomes you with me
To live where joys are ever known.
With me to that fair land where ceaseless ages roll,
And roll, where ceaseless ages roll.""")

# 381: SING ON, lower half of the page.
add('381', 'Farewell, my friends, weep not for me',
"""Farewell, my friends, weep not for me;
I'm going home to God;
I'll travel in the sacred way,
The path our fathers trod.
I'll meet my friends who've gone before,
Around the great white throne;
We'll shout and sing forevermore,
And know as we are known.""",
"""My joy thru life has been to sing
Of Him who died for me,
And when I stand before the King,
His blessed face I'll see.
All glory to the Son of God,
Who died upon the tree;
We'll shout and sing with one accord,
Thru all eternity.""")

add('383', "O what of all my suff'rings here",
"""O what of all my suff'rings here,
If, Lord, Thou count me meet
With that enraptured host t'appear,
And worship at Thy feet.
Give joy or grief, give ease or pain,
Take life or friends away,
But let me find them all again
In that eternal day.""",
"""O what hath Jesus bought for me,
Before my ravished eyes?
Rivers of life divine I see,
And trees of paradise.
I see a world of spirits bright,
Who taste the pleasures there,
They all are robed in spotless white,
And conqu'ring palms they bear.""")

add('460', 'Come on, my fellow pilgrims, come',
"""Come on, my fellow pilgrims, come,
And let us all be hast'ning home,
We soon shall land on yon blest shore,
Where pains and sorrows are no more,
There we our Jesus shall adore,
Forever blest.""",
"""No period then our joys shall know,
Secure from ev'ry mortal foe;
No sickness there, no want or pain
Shall e'er disturb our rest again,
When with Immanuel we reign,
Forever blest.""")

# 515: FEDERAL STREET, lower half of the page.
add('515', 'My dear Redeemer and my Lord',
"""My dear Redeemer and my Lord,
I read my duty in Thy Word;
But in Thy life the law appears,
Drawn out in living characters.""",
"""Such was Thy truth and such Thy zeal,
Such def'rence to Thy Father's will;
Such love and meekness so divine,
I would transcribe and make them mine.""",
"""Cold mountains and the midnight air
Witnessed the fervor of Thy prayer;
The desert Thy temptations knew,
Thy conflict and Thy vict'ry, too.""",
"""Be Thou my pattern; make me bear
More of Thy gracious image here;
Then God, the Judge, shall own my name
Among the foll'wers of the Lamb.""")

add('299', 'Lo, what a glorious sight appears',
"""Lo, what a glorious sight appears
To our believing eyes;
The earth and seas are passed away,
And the old rolling skies!""",
"""From the third heav'n where God resides,
That holy, happy place,
The New Jerusalem comes down,
Adorned with shining grace.""")

add('398', "I'm dying, Mother, dying now",
"""I'm dying, Mother, dying now,
Please raise my aching head,
And fan my heated, burning brow,
Your boy will soon be dead.
Turn o'er my pillow once again,
And kiss my fevered cheek;
I'll soon be freed from all the pain,
For now I am so weak.""")

add('428', 'And am I born to die',
"""And am I born to die,
To lay this body down!
And must my trembling spirit fly
Into a world unknown?""",
"""Waked by the trumpet's sound,
I from my grave shall rise;
And see the Judge with glory crowned,
And see the flaming skies.""")

# 254: Billings's anthem, pp. 254-259 (pages 255-259 restored to the sheet 2026-11-26 by add_continuation_pages.py).
add('254', 'I am the rose of Sharon and the lily of the valley',
"""I am the rose of Sharon and the lily of the valley;
As the lily among the thorns, so is my love among the daughters;
As the apple tree among the trees of the wood, so is my beloved among the sons.
I sat down under his shadow with great delight,
And his fruit was sweet to my taste.
He brought me to the banqueting house, his banner over me was love.
Stay me with flagons, comfort me with apples, for I am sick of love.
I charge you, O ye daughters of Jerusalem,
By the roes, and by the hinds of the field,
That you stir not up, nor awake my love, till he please.
The voice of my beloved! Behold! he cometh,
Leaping upon the mountains, skipping upon the hills.
My beloved spake, and said unto me,
Rise up, my love, my fair one, and come away.
For lo, the winter is past, the rain is over and gone.""")

add('270', 'Away, my unbelieving fear!',
"""Away, my unbelieving fear!
Fear shall in me no more have place;
My Savior doth not yet appear,
He hides the brightness of His face;
But shall I therefore let Him go,
And basely to the tempter yield?
No, in the strength of Jesus, no!
I never will give up my shield.""")

# 501: O'LEARY, lower half of the page. OCR dropped "not" in v1; the S.M. line needs 8 syllables (Doddridge's text).
add('501', 'And will the Judge descend',
"""And will the Judge descend,
And must the dead arise,
And not a single soul escape
His all-discerning eyes?""",
"""How will my heart endure
The terrors of that day,
When earth and heav'n before His face
Astonished shrink away?""",
"""But ere the trumpet shakes
The mansions of the dead,
Hark, from the gospel's cheering sound,
What joyful tidings spread!""")

add('418', 'There is a house not made with hands',
"""There is a house not made with hands,
Eternal and on high;
And here my spirit waiting stands
Till God shall bid it fly.""",
"""CHORUS:I long to see my friends again,
And hear them sweetly say,
Come, weary dove, Here is thy home,
Then fold thy wings and stay.""",
"""Shortly this prison of my clay
Must be dissolved and fall;
Then, O my soul, with joy obey
Thy heav'nly Father's call.""",
"""'Tis He, by His almighty grace,
That forms thee fit for heav'n;
And as an earnest of the place,
Has His own Spirit giv'n.""")

add('277', 'I know that my Redeemer lives',
"""I know that my Redeemer lives,
Glory, Hallelujah!
What comfort this sweet sentence gives,
Glory, Hallelujah!""",
"""CHORUS:Shout on, pray on, we're gaining ground,
Glory, hallelujah!
The dead's alive, and the lost is found,
Glory, hallelujah!""",
"""He lives to bless you with His love,
Glory, Hallelujah!
He lives to plead my cause above,
Glory, Hallelujah!""",
"""He lives to crush the fiends of hell,
Glory, Hallelujah!
He lives and doth within me dwell,
Glory, Hallelujah!""")

add('400', "Our praying time will soon be o'er",
"""Our praying time will soon be o'er,
Hallelujah,
We'll join with those gone on before,
Hallelujah.""",
"""CHORUS:Struggle on, struggle on,
Hallelujah,
Struggle on, for the work's most done,
Hallelujah.""",
"""To love and bless and praise the name,
Hallelujah,
Of Jesus Christ, the bleeding Lamb,
Hallelujah.""")

# 321: NEWNAN, lower half of the page (upper half is FUNERAL ANTHEM concluded, i.e. the end of 320).
add('321', 'Vain man, thy fond pursuits forbear',
"""Vain man, thy fond pursuits forbear,
Repent, thy end is nigh;
Death at the farthest can't be far,
O think before thou die.
Reflect, thou hast a soul to save,
Thy sins, how high they mount!
What are thy hopes beyond the grave?
How stands that dark account?""")

# 316 concludes at the top of page 317 ("New Hope. Concluded.").
add('316', 'Jesus, what shall I do to show',
"""Jesus, what shall I do to show
How much I love Thy charming name?
Let my whole heart with rapture glow,
Thy boundless goodness to proclaim.
Lord, if a distant glimpse of Thee
Can give such sweet, such vast delight,
What must the joy, the triumph be,
To dwell forever in Thy sight.""")

# 362: NORWICH, lower half of p. 362, continued on 363-364 (restored 2026-11-26).
add('362', "Oh, the delights, the heav'nly joys",
"""Oh, the delights, the heav'nly joys,
The glories of the place
Where Jesus sheds the brightest beams
Of His o'erflowing grace!""",
"""Sweet majesty and awful love
Sit smiling on His brow,
And all the glorious ranks above
At humble distance bow.""")

# 320 FUNERAL ANTHEM concludes at the top of page 321.
add('320', "I heard a great voice from heav'n",
"""I heard a great voice from heav'n saying unto me,
"Write from henceforth, Blessed are the dead that die in the Lord:
Yea, saith the Spirit, for they rest from their labors,
And their works which do follow them.\"""")

# 250: Jacob French's anthem, pp. 250-253 (pages 251-253 restored 2026-11-26).
add('250', 'I beheld, and lo, a great multitude',
"""I beheld, and lo, a great multitude, which no man could number:
Thousands of thousands, and ten times thousands,
Stood before the Lamb, and they had palms in their hands,
And they cease not day nor night, saying,
Holy, holy, holy, Lord God Almighty,
Which was, and is, and is to come.
And I heard a mighty angel flying thru the midst of heav'n,
Crying with a loud voice, Woe, woe, woe,
Be unto the earth by reason of the trumpet which is yet to sound.
And when the last trumpet sounded, the great men and nobles,
Rich men and poor, bond and free, gathered themselves together,
And cried to the rocks and mountains to fall upon them
And hide them from the face of Him that sitteth on the throne:
For the great day of the Lord is come, and who shall be able to stand?""")

add('387', "While trav'ling thro' the world below",
"""While trav'ling thro' the world below,
Where sore afflictions come,
My soul abounds with joy to know
That I will rest at home.""",
"""CHORUS:Carry me home, carry me home,
When my life is o'er;
Then carry me to my long-sought home,
Where pain is felt no more.""",
"""My soul's delight has been to sing
Of glorious days to come,
When I shall, with my God and King,
Forever rest at home.""",
"""Yes, when my eyes are closed in death,
My body cease to roam,
I'll bid farewell to all below,
And meet my friends at home.""",
"""And then I want these lines to be
Inscribed upon my tomb,
"Here lies the dust of S. R. P.,
His spirit sings at home.\"""")

# 549: PHILLIPS FAREWELL, lower half of the page.
add('549', 'My days on earth are almost gone',
"""My days on earth are almost gone,
The things I want can not be won;
It is the Lord that freely gives,
It's where He lives I want to live.""",
"""It is one thing I surely know,
It is to heav'n I want to go
To sing His praise where angels sing,
To praise my Lord and Savior King.""",
"""My life has been to sing God's praise
In hope of the eternal days;
I mean to do the best I can
And meet you in the promised land.""",
"""My friends have been so good to me,
And where you go I want to be;
My love for you no tongue can tell,
Dear loving friends, so fare you well.""")

add('231', 'Thou art passing away, thou art passing away',
"""Thou art passing away, thou art passing away,
Thy life has been brief as a midsummer day;
Thy forehead is pale, and thy pulses are low,
And thy once blooming cheek wears an ominous glow.""",
"""Thou art passing away from the beautiful earth,
Thy much lov'd abode, and the land of thy birth;
From its forests and fields, from its murmuring rills,
From its beautiful plains and its herbage-crowned hills.""",
"""Thou art passing away from thy kindred and friends,
And the last chain that bound thee, the spoiler now rends;
And thy last tones are falling on love's list'ning ear,
And now in thine eye shines the fond, parting tear.""")

# 409: the book prints "the dear object" (Watts: "objects").
add('409', 'How long, dear Savior, Oh, how long',
"""How long, dear Savior, Oh, how long
Shall this bright hour delay?
Fly swift around, ye wheels of time,
And bring the promised day.""",
"""The God of glory down to men
Removes His blest abode;
Men, the dear object of His grace,
And He, the loving God.""",
"""His own soft hand shall wipe the tears
From ev'ry weeping eye;
And pains and groans, and griefs and fears,
And death itself shall die.""")

# 391: the book prints "But when the gospel comes" (Watts: "where").
add('391', 'Behold the morning sun',
"""Behold the morning sun
Begins his glorious way;
His beams through all the nations run,
And life and light convey.""",
"""But when the gospel comes,
It spreads diviner light;
It calls dead sinners from their tombs,
And gives the blind their sight.""",
"""My gracious God, how plain
Are Thy directions giv'n,
Oh, may I never read in vain,
But find the path to heav'n.""")

add('149', 'The chariot! the chariot! its wheels roll in fire',
"""The chariot! the chariot! its wheels roll in fire,
As the Lord cometh down in the pomp of His ire!
Lo! self-moving it drives on its pathway of cloud,
And the heav'ns with the burden of Godhead are bowed.""",
"""The glory! the glory! around Him are poured
Mighty hosts of the angels that wait on the Lord;
And the glorified saints and the martyrs are there,
And there all who the palm-wreaths of victory wear.""",
"""The trumpet! the trumpet! the dead all have heard,
Lo, the depths of the stone-covered charnel are stirred:
From the sea, from the earth, from the south, from the north,
And the vast generations of man are come forth.""",
"""The judgment! the judgment! the thrones are all set,
Where the Lamb and the white-vested elders are met;
There all flesh is at once in the sight of the Lord,
And the doom of eternity hangs on His word.""",
"""O mercy! O mercy! look down from above,
Great Creator, on us, Thy sad children, with love;
When beneath to their darkness the wicked are driv'n,
May our justified souls find a welcome in heav'n.""")

add('212', "How pleasant 'tis to see",
"""How pleasant 'tis to see
Kindred and friends agree,
Each in his proper station move,
And each fulfill his part,
With sympathizing heart,
In all the cares of life and love.""")

add('222', 'Thy works of glory, mighty Lord',
"""Thy works of glory, mighty Lord,
That rul'st the boist'rous sea,
The sons of courage shall record,
Who tempt the dang'rous way.""",
"""At Thy command the winds arise,
And swell the tow'ring waves;
The men astonished mount the skies,
And sink in gaping graves.""")

add('374', 'Oh! sing with me of social spheres',
"""Oh! sing with me of social spheres
Where breathes in kindness mutual love,
Where no ungentle look appears,
Though faithfulness should ev'n reprove.
Come, sing of all that's bright and fair
In azure sky and beauteous earth,
Oh, sing of heav'n, our hopes are there,
With treasures of immortal worth.""")

add('350', 'O for a thousand tongues to sing',
"""O for a thousand tongues to sing
My great Redeemer's praise,
The glories of my God and King,
The triumphs of His grace.""",
"""He breaks the pow'r of cancelled sin,
He sets the pris'ner free;
His blood can make the foulest clean,
His blood availed for me.""",
"""My gracious Master and my God,
Assist me to proclaim,
To spread thro' all the earth abroad
The honors of Thy name.""")

add('139', 'Burst, ye emerald gates, and bring',
"""Burst, ye emerald gates, and bring
To my raptured vision
All th'ecstatic joys that spring
'Round the bright Elysian.
Lo, we lift our longing eyes,
Burst, ye intervening skies,
Sun of righteousness, arise;
Ope the gates of Paradise.""",
"""Floods of everlasting light
Freely flash before Him;
Myriads, with supreme delight,
Instantly adore Him.
Angel trumps resound His fame,
Lutes of lucid gold proclaim
All the music of His name;
Heaven echoing the theme.""",
"""Four-and-twenty elders rise
From their princely station;
Shout His glorious victories,
Sing the great salvation;
Cast their crowns before His throne,
Cry in reverential tone,
"Glory give to God alone,
Holy, holy, holy One!\"""")

add('230', 'As pants the hart for cooling streams',
"""As pants the hart for cooling streams,
When heated in the chase;
So longs my soul, O God, for Thee,
And Thy refreshing grace.
Oh, for converting grace, and oh,
For sanctifying pow'r;
Lord, we ask in Jesus' name,
A sweet, refreshing show'r.""",
"""For Thee, my God, the living God,
My thirsty soul doth pine;
Oh, when shall I behold Thy face,
Thy majesty divine?
Why restless, why cast down, my soul?
Hope still; and thou shalt sing
Praise of Him who is thy God,
Thy health's eternal spring.""")

add('332', 'Hail, ye sighing sons of sorrow',
"""Hail, ye sighing sons of sorrow;
Learn with me your certain doom;
Learn with me your fate tomorrow —
Dead, perhaps, laid in the tomb!
See all nature fading, dying,
Silent, all things seem to mourn;
Life from vegetation flying,
Calls to mind the mould'ring urn.""",
"""Oft the autumn tempest rising,
Makes the lofty forest nod;
Scenes of nature, how surprising,
Read in nature, Nature's God.
And our sov'reign sole Creator
Lives eternal in the sky,
While we mortals yield to nature,
Bloom awhile, then fade and die.""",
"""Fast my sun of life's declining,
Soon 'twill set in dismal night;
But my hopes, pure and refining,
Rest in future life and light.
Cease then trembling, fearing, sighing,
Death will break the sullen gloom;
Soon my spirit, flutt'ring, flying,
Shall be borne beyond the tomb.""")

# 304: MORGAN, continued on p. 305 (restored 2026-11-26).
add('304', 'With songs and honors sounding loud',
"""With songs and honors sounding loud,
Address the Lord on high!
Over the heav'ns He spreads His cloud,
And waters veil the sky.
He sends His show'rs of blessings down,
To cheer the plains below;
He makes the grass the mountains crown,
And corn in valleys grow.""")

# 445: PASSING AWAY, lower half of the page.
add('445', 'And must I be to judgment brought',
"""And must I be to judgment brought,
And answer in that day
For ev'ry vain and idle thought,
And ev'ry word I say?""",
"""CHORUS:We are passing away, we are passing away,
We are passing away to that great judgment day.""",
"""Yes, ev'ry secret of my heart
Shall shortly be made known,
And I receive my just desert
For all that I have done.""",
"""How careful, then, ought I to be;
With what religious fear,
Who such a strict account must give
For my behavior here.""")

add('319', 'O when shall I see Jesus',
"""O when shall I see Jesus,
And reign with Him above?
And from the flowing fountain
Drink everlasting love?
Shout glory, hallelujah.""",
"""CHORUS:When we all get to heaven,
We will shout aloud and sing,
Shout glory, hallelujah.
Religion is a fortune,
And heaven is a home,
Shout glory, hallelujah.""",
"""When shall I be delivered
From this vain world of sin?
And with my blessed Jesus
Drink endless pleasures in?
Shout glory, hallelujah.""")

add('517', 'How shall the young secure their hearts',
"""How shall the young secure their hearts
And guard their lives from sin?
Thy Word the choicest rule imparts,
To keep the conscience clean.""",
"""Thy Word is everlasting truth,
How pure is ev'ry page!
That holy book shall guide our youth,
And well support our age.""")

add('289', 'There is a land of pure delight',
"""There is a land of pure delight,
Where saints immortal reign;
Infinite day excludes the night,
And pleasures banish pain.""",
"""There everlasting spring abides,
And never-with'ring flow'rs;
Death, like a narrow sea, divides
This heav'nly land from ours.""",
"""Sweet fields beyond the swelling flood
Stand dressed in living green;
So to the Jews old Canaan stood,
While Jordan rolled between.""",
"""But tim'rous mortals start and shrink
To cross this narrow sea,
And linger, shiv'ring on the brink,
And fear to launch away.""",
"""O could we make our doubts remove,
Those gloomy doubts that rise,
And see the Canaan that we love
With unbeclouded eyes.""",
"""Could we but climb where Moses stood,
And view the landscape o'er,
Not Jordan's stream, nor death's cold flood
Should fright us from the shore.""")

add('392', 'There is a land of pure delight',
"""There is a land of pure delight,
Where saints immortal reign,
Infinite day excludes the night,
And pleasures banish pain.
There everlasting spring abides,
And never with'ring flow'rs;
Death, like a narrow sea, divides
This heav'nly land from ours.""",
"""There I shall bathe my weary soul
In seas of heav'nly rest,
And not a wave of trouble roll
Across my peaceful breast.
When we've been there ten thousand years,
Bright shining as the sun,
We've no less days to sing God's praise
Than when we first begun.""")

# 234: REVERENTIAL ANTHEM, concluded at the top of p. 235.
add('234', 'Give unto the Lord the glory due unto His name',
"""Give unto the Lord the glory due unto His name:
Come into His courts,
Worship the Lord in the beauty of holiness.
Fear before Him all the earth,
He shall judge the people righteously.
Let the heav'ns rejoice, and the earth be glad before the Lord,
For He cometh to judge the world with righteousness,
And the people with His truth.""")

# 503: LLOYD, lower half of the page. "a drop of Thy real joy" as printed.
add('503', 'My Savior and my King',
"""My Savior and my King,
Thy beauties are divine;
Thy lips with blessing overflow,
And ev'ry grace is Thine.""",
"""The smilings of Thy face,
How amiable they are;
'Tis heav'n to rest in Thine embrace
And nowhere else but there.""",
"""Nor earth, nor all the sky,
Can one delight afford;
No, not a drop of Thy real joy,
Without Thy presence, Lord.""")

add('341', 'I came to the place where the lone pilgrim lay',
"""I came to the place where the lone pilgrim lay,
And pensively stood by his tomb,
When in a low whisper I heard something say,
"How sweetly he sleeps here alone.\"""",
"""The tempest may howl, and the loud thunders roar,
And gathering storms may arise,
Yet calm are his feelings, at rest is his soul,
The tears are all wiped from his eyes.""",
"""The cause of his Master propelled him from home,
He bade his companions farewell;
He blessed his dear children, who for him now mourn,
In far distant regions they dwell.""",
"""He wandered an exile and stranger from home,
No kindred or relative nigh;
He met the contagion and sank to his tomb,
His soul flew to mansions on high.""",
"""O tell his companions and children most dear,
To weep not for him, now he's gone;
The same God that led Him through scenes most severe
Has kindly assisted him home.""")

add('368', 'A few more days on earth to spend',
"""A few more days on earth to spend,
And all my toils and cares shall end,
And I shall see my God and friend,
And praise His name on high;
No more to sigh or shed a tear,
No more to suffer pain or fear,
But God and Christ and heav'n appear
Unto the raptured eye.""")

add('440', 'My soul, come meditate the day',
"""My soul, come meditate the day,
And think how near it stands,
When thou must quit this house of clay,
And fly to unknown lands.""",
"""And you, mine eyes, look down and view
The hollow, gaping tomb;
This gloomy prison waits for you,
Whene'er the summons come.""")

# 558: LIVING STREAMS, pp. 558-560 (559 restored 2026-11-26; 560 top is the conclusion).
add('558', 'My Shepherd is the Lord most high',
"""My Shepherd is the Lord most high,
And all my wants He will supply,
In pastures green He makes me lie,
And leads by streams that never die.
He in His mercy doth restore
My soul when sinking in distress,
For His name's sake He evermore
Leads me in paths of righteousness.""",
"""Yea, though I walk through death's dark vale,
E'en there no evil shall I fear,
Because Thy presence shall not fail,
Thy rod and staff my soul shall cheer.
For me a table Thou hast spread
Before the faces of my foes;
With oil Thou dost anoint my head,
My cup is full and overflows.""")

# 365: SOUTHWELL, concluded on p. 366 (restored 2026-11-26).
add('365', "'Tis finished, 'tis finished",
"""'Tis finished, 'tis finished, 'tis finished, 'tis finished,
The Redeemer said,
And meekly bowed His dying head.
While we the sentence scan,
Come sinners, and observe the word,
Behold the conquest of the Lord,
Complete for sinful man,
Complete, complete, complete for sinful man.""")

# 544: PRAISE HIM, lower half of the page.
add('544', "I'll praise Him while He gives me breath",
"""I'll praise Him while He gives me breath,
I long to praise Him after death.
I'll praise Him when I'm called to die,
And shout salvation when I die.""",
"""Time soon shall stop my fleeting breath,
And in His arms resigned to death,
My trembling soul to all can tell
That Jesus doeth all things well.""",
"""Then I shall see Him face to face,
And praise Him in that holy place.
My theme thru all eternity
Shall glory, glory, glory be.""")

add('337', "What's this that in my soul is rising?",
"""What's this that in my soul is rising?
Is it grace? Is it grace?
Which makes me keep for mercy crying,
Is it grace? Is it grace?
This work that's in my soul begun,
It makes me strive all sin to shun,
It plants my soul beneath the sun,
Mercy's free! Mercy's free!""",
"""Great God of love, I can but wonder,
Mercy's free! Mercy's free!
Though I've no price at all to tender,
Mercy's free! Mercy's free!
Though mercy's free, our God is just,
And if a soul should e'er be lost,
This will torment the sinner most;
Mercy's free! Mercy's free!""",
"""This truth through all our life shall cheer us,
Mercy's free! Mercy's free!
And through the vale of death shall bear us,
Mercy's free! Mercy's free!
And when to Jordan's bank we come,
And cross the raging billows' foam,
We'll sing, when safely landed home:
Mercy's free! Mercy's free!""")

# 466: HAYNES CREEK, concluded at the top of p. 467.
add('466', 'A throne of grace, then let us go',
"""A throne of grace, then let us go
And offer up our prayer;
A gracious God will mercy show
To all that worship there.
A throne of grace, oh, at that throne
Our knees have often bent,
And God has showered His blessing down
As oft, as often as we went.""")

add('406', 'I want to live a Christian here',
"""I want to live a Christian here,
I want to die a-shouting,
I want to feel my Savior near,
While soul and body's parting.
I want to see bright angels stand
And waiting to receive me,
To bear my soul to Canaan's land,
Where Christ has gone before me.""",
"""My heart is often made to mourn
Because I'm faint and feeble,
And when my Savior seems to frown,
My soul is fill'd with trouble.
But when He doth again return,
And I repent my folly,
'Tis then I after glory run,
And still my Jesus follow.""",
"""I have my bitter and my sweet
While through this world I travel,
Sometimes I shout and often weep,
Which makes my foes to marvel.
But let them think and think again,
I feel I'm bound for heaven;
I hope I shall with Jesus reign,
I therefore still will praise Him.""")

add('144', 'Hark! the jubilee is sounding',
"""Hark! the jubilee is sounding,
O the joyful news is come;
Free salvation is proclaimed
In and through God's only Son.
Now we have the invitation
To the meek and lowly Lamb.
Glory, honor, and salvation,
Christ, the Lord, is come to reign.""",
"""Come, dear friend, and don't neglect it,
Come to Jesus in your prime;
Great salvation, don't reject it,
O receive it, now's your time;
Now the Savior is beginning
To revive His work again.
Glory, honor, and salvation;
Christ, the Lord, is come to reign.""",
"""Now let each one cease from sinning,
Come and follow Christ, the way;
We shall all receive a blessing,
If from Him we do not stray:
Golden moments we've neglected,
Yet the Lord invites again!
Glory, honor, and salvation,
Christ, the Lord, is come to reign.""",
"""Let us run our race with patience,
Looking unto Christ the Lord,
Who doth live and reign for ever,
With His Father and our God;
He is worthy to be praised,
He is our exalted King.
Glory, honor, and salvation,
Christ, the Lord, is come to reign.""",
"""Come, dear children, praise your Jesus,
Praise Him, praise Him evermore;
May His great love now constrain us,
His great name for to adore.
O then let us join together,
Crowns of glory to obtain.
Glory, honor, and salvation;
Christ, the Lord, is come to reign.""")

# 528: SHOWERS OF BLESSINGS, concluded on p. 529 (restored 2026-11-26).
add('528', 'With songs and honors sounding loud',
"""With songs and honors sounding loud,
Address the Lord on high.
Over the heav'ns He spreads His clouds,
And waters veil the sky.
He sends His show'rs of blessings down
To cheer the plains below.
He makes the grass the mountains crown,
And corn in valleys grow.""")

# 467: LISBON, lower half of the page (upper half is HAYNES CREEK concluded). Book: "To feast" (Watts: "And feasts").
add('467', 'Welcome, sweet day of rest',
"""Welcome, sweet day of rest,
That saw the Lord arise;
Welcome to this reviving breast
And these rejoicing eyes.""",
"""The King Himself comes near,
To feast His saints today;
Here we may sit and see Him here,
And love, and praise, and pray.""")

add('208', 'Farewell, my loving friends, farewell',
"""Farewell, my loving friends, farewell,
I have no home or stay with you;
I'll take my staff and travel on
Till I a better world can view.""")

add('151', 'Behold, the Judge descends',
"""Behold, the Judge descends, His guards are nigh;
Tempests and fire attend Him down the sky;
Heav'n, earth and hell draw near, let all things come
To hear His justice and the sinner's doom;
But gather first, my saints, the Judge commands,
Bring them, ye angels, from their distant lands.""")

add('287', 'The Lord will happiness divine',
"""The Lord will happiness divine
On contrite hearts bestow;
Then tell me, gracious God, is mine
A contrite heart, or no?""",
"""I hear, but seem to hear in vain,
Insensible as steel;
If aught is felt, 'tis only pain
To find I cannot feel.""",
"""I sometimes think myself inclined
To love Thee, if I could;
But often feel another mind
Averse to all that's good.""",
"""My best desires are faint and few,
I fain would strive for more;
But, when I cry, "My strength renew,"
Seem weaker than before.""",
"""Thy saints are comforted, I know,
And love Thy house of prayer;
I sometimes go where others go,
But find no comfort there.""")

# 499: AT REST, lower half of the page. Verse 3 by Floyd M. Frederick, 1960.
add('499', 'The world can never give',
"""The world can never give
The bliss for which we sigh;
'Tis not the whole of life to live,
Nor all of death to die.""",
"""Beyond this vale of tears
There is a life above,
Unmeasured by the flight of years,
An endless life of love.""",
"""Farewell, dear friends, farewell
For just a little while;
We'll meet and sing on Heaven's shore,
Where parting comes no more.""")

add('483', "I'm not ashamed to own my Lord",
"""I'm not ashamed to own my Lord,
Or to defend His cause,
Maintain the honor of His Word,
The glory of His cross.
Jesus, my God, I know His name,
His name is all my trust,
Nor will He put my soul to shame,
Nor let my hope be lost.""",
"""Firm as His throne His promise stands,
And He can well secure
What I've committed to His hands
Till the decisive hour.
Then will He own my worthless name
Before His Father's face,
And in the new Jerusalem
Appoint my soul a place.""")

# 280: WESTFORD, concluded on p. 281 (restored 2026-11-26).
add('280', 'Far from my thoughts, vain world, be gone',
"""Far from my thoughts, vain world, be gone,
Let my religious hours alone;
Fain would my eyes my Savior see,
I wait a visit, Lord, from Thee.""",
"""My heart grows warm with holy fire,
And kindles with a pure desire;
Come, my dear Jesus, from above,
And feed my soul with heav'nly love.""",
"""Blest Jesus, what delicious fare!
How sweet Thine entertainments are!
Never did angels taste above
Redeeming grace and dying love.""")

add('421', 'The happy day will soon appear',
"""The happy day will soon appear,
And we'll all shout together in that morning,
When Gabriel's trumpet you shall hear,
And we'll all shout together in that morning.""",
"""CHORUS:Sweet morning, sweet morning,
And we'll all shout together in that morning.""",
"""Behold the righteous marching home,
And we'll all shout together in that morning,
And all the angels bid them come,
And we'll all shout together in that morning.""")

# 548: WOOTTEN, concluded at the top of p. 549.
add('548', 'I soon shall view the promised land',
"""I soon shall view the promised land,
I soon shall sing with the angels' band,
For Jesus' blood has made me free;
And I soon shall sing in eternity.
I want to live for Jesus ev'ry day,
I want to sing His praises once again,
I want to feel that He is ever near,
To guard and guide my weary soul
To that eternal world of joy.""")

add('475', 'Give me a calm, a thankful heart',
"""Give me a calm, a thankful heart,
From ev'ry murmur free;
The blessing of Thy grace impart,
And make me live to Thee.""",
"""Let the sweet hope that Thou art mine
My life and death attend;
Thy presence through my journey shine,
And crown my journey's end.""")

# 539: SUPPLICATION, lower half of the page.
add('539', 'Glory to Thee, my God on high',
"""Glory to Thee, my God on high,
For all the blessings of this life;
Oh, let Thy mercy fill my heart,
And let all fears from me depart.""",
"""Oh, let Thy thought and praise arise
In grateful anthems in the skies;
Take Thou my soul when life is o'er
To live with Thee forevermore.""")

add('360', "Hosanna to Jesus, my soul's fill'd with praises",
"""Hosanna to Jesus, my soul's fill'd with praises,
Come, O my dear brethren, and help me to sing;
No music so charming, no look is so warming,
It gives life and comfort and gladness within.
Hosanna is ringing: O how I love singing,
There's nothing so sweet as the sound of His name;
The angels in glory repeat the glad story
Of love which in Jesus is made known to man.""",
"""Hosanna to Jesus! my soul how it pleases
To see sinners falling and crying to God;
Then shouting and praising, they cry, "'Tis amazing;
We've found peace and pardon in Jesus' blood!"
Hosanna is ringing, hark, how they are singing,
"All glory to Jesus, we've tasted His love!"
The kingdom of heaven to mortals is given,
And rolls through my soul from the mansions above.""")

# 193: HUNTINGTON, lower half of p. 193, concluded on p. 194 (restored 2026-11-26).
add('193', 'Lord, what a thoughtless wretch was I',
"""Lord, what a thoughtless wretch was I
To mourn and murmur and repine,
To see the wicked placed on high,
In pride and robes of honor shine.
But oh, their end, their dreadful end!
Thy sanctuary taught me so;
On slipp'ry rocks I see them stand,
And fiery billows roll below.""")

add('463', 'Lord, how divine Thy comforts are',
"""Lord, how divine Thy comforts are,
How heav'nly is the place,
Where Jesus spreads the sacred feast
Of His redeeming grace.
Our humble faith is made to rise
While sitting 'round His throne,
And back to Calvary it flies
To view its groaning Lord.""")

add('369', "Oh, tell me no more of this world's vain store",
"""Oh, tell me no more of this world's vain store,
The time for such trifles with me now is o'er.
A country I found where true joys abound;
To dwell I'm determined on that happy ground.""",
"""CHORUS:Send a blessing, send a blessing, send a blessing,
Send a blessing, send a blessing just now,
Just now, just now, send a blessing just now.""",
"""The souls that believe, in paradise live,
And me in that number will Jesus receive;
My soul, don't delay — He calls thee away;
Rise, follow Thy Savior and bless the glad day.""",
"""But this I do find: we two are so joined,
He'll not live in glory and leave me behind;
So this is the race I'm running through grace,
Henceforth — till admitted to see my Lord's face.""")

add('214', 'Oh, if my soul was formed for woe',
"""Oh, if my soul was formed for woe,
How would I vent my sighs!
Repentance should like rivers flow
From both my streaming eyes.
'Twas for my sins my dearest Lord
Hung on that cursed tree,
And groaned away His dying life,
For thee, my soul, for thee.""")

add('379', 'My span of life will soon be gone',
"""My span of life will soon be gone,
The passing moments say;
As length'ning shadows o'er the mead
Proclaim the close of day.
Oh, that my heart might dwell aloof
From all created things,
And learn that wisdom from above
Whence true contentment springs.""",
"""Ere first I drew this vital breath,
From nature's prison free,
Crosses in number, measure, weight,
Were written, Lord, for me.
But Thou my Shepherd, Friend, and Guide,
Hast kindly led me on,
Taught me to rest my fainting head
On Christ, the Corner-stone.""",
"""So comforted and so sustained
With dark events I strove,
And found them rightly understood,
All messengers of love;
With silent and submissive awe,
Adored a chast'ning God,
Revered the terrors of His law,
And humbly kissed the rod.""")

add('327', 'Hark! the Redeemer from on high',
"""Hark! the Redeemer from on high,
Sweetly invites His fav'rites nigh,
From caves of darkness and of doubt,
He gently speaks and calls us out.
Come, my beloved, haste away,
Cut short the hours of thy delay;
Fly like a youthful hart or roe,
Over the hills where spices grow.""")

add('545', 'Dark and thorny is the desert',
"""Dark and thorny is the desert,
Through which pilgrims make their way,
But beyond this vale of sorrow
Is a land of perfect day.
Tired and thirsty are the pilgrims
As they cross the burning sand,
But the Master walks beside them
Till they reach the heav'nly land.""")

add('329', 'When for eternal worlds we steer',
"""When for eternal worlds we steer,
And seas are calm and skies are clear,
And faith in lively exercise,
And distant hills of Canaan rise,
The soul for joy then claps her wings,
And loud her hallelujah sings,
Vain world, adieu.""",
"""With cheerful hope her eyes explore
Each landmark on the distant shore:
The trees of life, the pastures green,
The crystal stream, delightful scene.
Again for joy she claps her wings,
And loud her lovely sonnet sings,
Vain world, adieu.""",
"""The nearer still she draws to land,
More eager all her pow'rs expand;
With steady helm, and free-bent sail,
Her anchor drops within the veil.
Again for joy she claps her wings,
And her celestial sonnet sings,
I'm there at last.""")

add('504', 'When we our wearied limbs to rest',
"""When we our wearied limbs to rest
Sat down by proud Euphrates' stream,
We wept with doleful thoughts oppressed,
And Zion was our mournful theme.""",
"""Our harps that when with joy we sung
Were wont their tuneful parts to bear,
With silent strings neglected hung
On willow trees that withered there.""")

# 536: SWEET MAJESTY, concluded on p. 537 (restored 2026-11-26).
add('536', "Oh, the delights, the heav'nly joys",
"""Oh, the delights, the heav'nly joys,
The glories of the place,
Where Jesus sheds the brightest beams
Of His o'erflowing grace.
Sweet majesty and awful love
Sit smiling on His brow,
And all the glorious ranks above
At humble distance bow.""")

add('401', 'Go, preachers, and tell it to the world',
"""Go, preachers, and tell it to the world,
Go, preachers, and tell it to the world,
Go, preachers, and tell it to the world,
Poor mourners found a home at last.""",
"""CHORUS:Through free grace and a dying Lamb,
Through free grace and a dying Lamb,
Through free grace and a dying Lamb,
Poor mourners found a home at last.""",
"""Go, fathers, and tell it to the world,
Go, fathers, and tell it to the world,
Go, fathers, and tell it to the world,
Poor mourners found a home at last.""",
"""Go, mothers, and tell it to the world,
Go, mothers, and tell it to the world,
Go, mothers, and tell it to the world,
Poor mourners found a home at last.""")

add('155', 'How long, dear Savior, O how long',
"""How long, dear Savior, O how long
Shall this bright hour delay?
Fly swift around, ye wheels of time,
And bring the promised day.""",
"""From the third heav'n where God resides,
That holy, happy place,
The New Jerusalem comes down,
Adorned with shining grace.""")

add('402', 'The Lord my pasture shall prepare',
"""The Lord my pasture shall prepare,
And feed me with a shepherd's care;
His presence shall my wants supply,
And guard me with a watchful eye;
My noonday walks He shall attend,
And all my midnight hours defend.""",
"""With gloomy horrors overspread,
Though in the paths of death I tread;
My steadfast heart shall fear no ill,
For Thou, O Lord, art with me still;
Thy friendly crook shall give me aid,
And guide me through the dreadful shade.""")

add('511', 'Look up, my soul, with cheerful eyes',
"""Look up, my soul, with cheerful eyes,
See where the great Redeemer lives,
I'll build an altar to His name,
And to the world proclaim His grace.""")

# 306: OXFORD, lower half of p. 306, concluded on p. 307 (restored 2026-11-26).
add('306', 'Shepherds, rejoice! Lift up your eyes',
"""Shepherds, rejoice! Lift up your eyes,
And send your fears away:
News from the region of the skies —
A Savior's born today!
Jesus, the God whom angels fear,
Comes down to dwell with you;
Today He makes His entrance here,
But not as monarchs do.""",
"""No gold nor purple swaddling bands,
Nor royal shining things,
A manger for His cradle stands,
And holds the King of kings.
Go, shepherds, where the infant lies,
And see His humble throne;
With tears of joy in all your eyes,
Go, shepherds, kiss the Son.""")

add('288', 'Ye fleeting charms of earth, farewell',
"""Ye fleeting charms of earth, farewell,
Your springs of joy are dry;
My soul now seeks another home,
A brighter world on high.""",
"""CHORUS:I'm a long time trav'ling here below,
I'm a long time trav'ling away from home,
I'm a long time trav'ling here below
To lay this body down.""",
"""Farewell, my friends, whose tender care
Has long engaged my love;
Your fond embrace I now exchange
For better friends above.""")

# 500: LIVING HOPE, concluded at the top of p. 501.
add('500', 'Blest be the everlasting God',
"""Blest be the everlasting God,
The Father of our Lord;
Be His abounding mercy praised,
His majesty adored.
When from the dead He raised His Son
And called Him to the sky,
He gave our souls a living hope
That they should never die.""",
"""Saints by the pow'r of God are kept,
Till the salvation come;
We walk by faith as strangers here,
Till Christ shall call us home.""")

add('334', 'O come, come away',
"""O come, come away,
From labor now reposing,
Our jubilee has set us free —
O come, come away!
Come, hail the day that celebrates
The ransom of th'inebriates
From all that does intoxicate,
O come, come away!""",
"""We welcome you here!
With heart and hand wide open,
Ye gallant sons of temperance —
We welcome you here!
Heav'n's blessings on your plans, we pray!
Ye come our sinking friends to save,
And rescue from a drunkard's grave;
We welcome you here!""",
"""We welcome you here!
Ye who with taste perverted
Have seized the cup, and drank it up —
We welcome you here!
Come, join us in our holy aim,
The poor besotted to reclaim,
The broken heart to cheer again;
O come, sign the pledge!""")

add('484', 'Come, saints and sinners, hear me tell',
"""Come, saints and sinners, hear me tell
The wonders of Emmanuel,
Who saved me from a burning hell,
And brought my soul with Christ to dwell,
And gave me heav'nly union.""",
"""When Jesus saw me from on high,
Beheld my soul in ruin lie,
He looked on me with pitying eye,
And said to me as He passed by,
"With God you have no union.\"""",
"""\"O God, have mercy," then said I,
And looked this way and that to fly;
It grieved me sore that I must die;
I strove salvation then to buy,
But still I had no union.""",
"""But when depressed and lost in sin,
My dear Redeemer took me in,
And with His blood He washed me clean,
And O what seasons I have seen,
Since first I felt this union!""")

add('301', 'With songs and honors sounding loud',
"""With songs and honors sounding loud,
Address the Lord on high;
Over the heav'ns He spreads His clouds,
And waters veil the sky.
He sends His show'rs of blessings down
To cheer the plains below;
He makes the grass the mountains crown,
And corn in valleys grow.""",
"""His steady counsels change the face
Of each declining year;
He bids the sun cut short his race,
And wintry days appear.
On us His providence has shone,
With gentle shining rays;
O, may our lips and lives make known
His goodness and His praise.""")

add('388', 'Come, tell of your ship and what is her name?',
"""Come, tell of your ship and what is her name?
Oh, tell me, happy sailor!
Come, tell of your captain, what is his fame?
Oh, tell me, happy sailor!""",
"""CHORUS:She's the old ship of Zion, hallelu! hallelu!
And her captain, Judah's Lion, hallelujah.""",
"""Say, is her keel sound, her garner well stored?
Oh, tell me, happy sailor!
And will she leave other comrades on board?
Oh, tell me, happy sailor!""",
"""She will land us safe on Canaan's bright shore,
Oh, glory, hallelujah!
We'll land with our friends, who've gone on before,
Oh, glory, hallelujah!""")

# 165: FAMILY BIBLE, concluded at the top of p. 166.
add('165', 'How painfully pleasing the fond recollection',
"""How painfully pleasing the fond recollection
Of youthful connection and innocent joy,
While blessed with parental advice and affection,
Surrounded with mercy and peace from on high.
I still view the chairs of my father and mother,
The seats of their offspring, as ranged on each hand,
And the richest of books, which excels ev'ry other,
The family Bible that lay on the stand.""",
"""The Bible, that volume of God's inspiration,
At morning and ev'ning could yield us delight,
The prayers of our father, a sweet invocation,
For mercy by day and for safety at night.
O hymns of thanksgiving with harmon'ous sweetness,
As warmed by the hearts of the family band,
Hath raised us from earth to that rapturous dwelling
Described in the Bible that lay on the stand.""")

add('142', "Through ev'ry age, eternal God",
"""Through ev'ry age, eternal God,
Thou art our rest, our safe abode;
High was Thy throne ere heav'n was made,
Or earth Thy humble footstool laid.""")

add('216', 'No burning heats by day',
"""No burning heats by day,
Nor blasts of evening air,
Shall take my health away,
If God be with me there.
Thou art my sun and Thou my shade,
To guard my head by night or noon.""")

add('224', "When thro' the torn sail the wild tempest is streaming",
"""When thro' the torn sail the wild tempest is streaming,
When o'er the dark wave the red lightning is gleaming,
Nor hope lends a ray the poor seaman to cherish,
We fly to our Maker, Save, Lord, or we perish.""")

# 95: VERNON, lower half of the page.
add('95', 'Come, O Thou traveler unknown',
"""Come, O Thou traveler unknown,
Whom still I hold, but cannot see;
My company before is gone,
And I am left alone with Thee.
With Thee all night I mean to stay,
And wrestle till the break of day.""",
"""In vain Thou strugglest to get free,
I never will unloose my hold;
Art Thou the Man that died for me?
The secret of Thy love unfold.
Wrestling, I will not let Thee go,
Till I Thy name, Thy nature know.""")

add('282', "Farewell, vain world! I'm going home!",
"""Farewell, vain world! I'm going home!
My Savior smiles and bids me come,
And I don't care to stay here long!
Sweet angels beckon me away,
To sing God's praise in endless day,
And I don't care to stay here long!""",
"""CHORUS:Right up yonder, Christians, away up yonder,
O yes, my Lord, for I don't care to stay here long.""",
"""I'm glad that I am born to die,
From grief and woe my soul shall fly,
And I don't care to stay here long!
Bright angels shall convey me home,
Away to New Jerusalem,
And I don't care to stay here long!""")

add('480', 'There upon the cross of Calvary',
"""There upon the cross of Calvary
Our blessed Savior died;
There between two thieves our blessed Lord
For us was crucified.""",
"""CHORUS:Oh, His blood was shed that we might live
With Him when life is o'er,
And upon the clouds of glory ride
Safe to that peaceful shore.""",
"""Oh! He suffered there for guilty man,
His life so freely gave,
When He paid the debt we could not pay
And triumphed o'er the grave.""")

add('196', 'Angels in shining order stand',
"""Angels in shining order stand
Around the Savior's throne;
They bow with rev'rence at His feet,
And make His glories known.
Those happy spirits sing His praise
To all eternity;
But I can sing redeeming grace,
For Jesus died for me.""")

add('197', 'The cross of Christ inspires my heart',
"""The cross of Christ inspires my heart
To sing redeeming grace;
Awake, my soul, and bear a part
In my Redeemer's praise.
Oh! who can be compared to Him
Who died upon the tree?
This is my dear delightful theme,
That Jesus died for me.""")

add('211', 'Where nothing dwelt but beasts of prey',
"""Where nothing dwelt but beasts of prey,
Or men as fierce and wild as they,
He bids th'oppressed and poor repair,
And builds them towns and cities there.
They sow the fields, and trees they plant,
Whose yearly fruit supplies their want;
Their race grows up from fruitful stocks,
Their wealth increases with their flocks.""")

add('215', 'Young people all, attention give',
"""Young people all, attention give,
And hear what I do say;
I want your souls with Christ to live,
In everlasting day.
Remember, you are hast'ning on
To death's dark, gloomy shade;
Your joys on earth will soon be gone,
Your flesh in dust be laid.""")

# 260: FAREWELL ANTHEM, pp. 260-262 (261-262 restored 2026-11-26).
add('260', 'My friends, I am going a long and tedious journey',
"""My friends, I am going a long and tedious journey,
Never to return.
I am going a long journey, never to return;
Fare you well, my friends,
And God grant we may meet together in that world above,
Where trouble shall cease and harmony shall abound.
Hark! hark! my dear friends, for death hath called me,
And I must go, and lie down in the cold and silent grave,
Where the mourners cease from mourning,
And the pris'ner is set free,
Where the rich and the poor are both alike.
Fare you well, fare you well, fare you well, my friends.""")

add('272', 'Now, in the heat of youthful blood',
"""Now, in the heat of youthful blood,
Remember your Creator God;
Behold the months come hast'ning on,
When you shall say, My joys are gone.""")

# 456: the second section is printed once and sung after both stanzas.
add('456', 'Sing, O ye ransomed of the Lord',
"""Sing, O ye ransomed of the Lord,
Your great Redeemer sing;
Pilgrims for Zion's city bound,
Be joyful in your King,""",
"""March on in your Redeemer's strength,
Pursue His footsteps still;
Pilgrims for Zion's city bound,
Be joyful in your King,""",
"""CHORUS:Be joyful in your King,
A hand divine shall lead you on,
Thru all the blissful road,
Till to the sacred mount you rise,
And see your smiling God.""")

add('228', 'O for a shout of sacred joy',
"""O for a shout of sacred joy
To God the sov'reign King!
Let ev'ry land their tongues employ,
And hymns of triumph sing.""")

add('449', 'There is a place where my hopes are stayed',
"""There is a place where my hopes are stayed,
My heart and my treasures are there,
Where virtue and blessings never fade,
And fields are eternally fair.
That blissful place is my fatherland,
By faith its delights I explore,
Come, favor my flight, angelic band,
And waft me in peace to the shore.""")

add('534', 'The mighty hand of God doth reign',
"""The mighty hand of God doth reign,
As in the ages past,
His blood has entered death's domain
To guide us home at last.
His praise we'll sing the earth around,
His praise we'll sing,
And upward lift our eyes.""",
"""When sun and moon, and earth, and stars,
And time shall be no more,
Through His own blood and battle scars
We'll land on Canaan's shore.
His praise forever we shall sing,
His praise we'll sing,
And mount the upper sky.""")

add('169', 'Come, sound His praise abroad',
"""Come, sound His praise abroad,
And hymns of glory sing;
Jehovah is the sov'reign God,
The universal King.
He formed the deep unknown,
He gave the seas their bound;
The wat'ry worlds are all His own,
And all the solid ground.""",
"""Come, worship at His throne,
Come, bow before the Lord;
We are His work, and not our own:
He formed us by His Word.
Today attend His voice,
Nor dare provoke His rod;
Come, like the people of His choice,
And own your gracious God.""")

add('171', 'Lord, in the morning Thou shalt hear',
"""Lord, in the morning Thou shalt hear
My voice ascending high;
To Thee will I direct my prayer,
To Thee lift up mine eye.""",
"""Up to the hills where Christ is gone
To plead for all His saints,
Presenting at His Father's throne
Our songs and our complaints.""")

add('465', 'I have my troubles here below',
"""I have my troubles here below
As the narrow way I follow,
But there's a land of peace and rest,
Where there's no trouble or sorrow.
Yes, my loved ones now are over there,
And I know I soon will follow,
I'll see my Savior in that land
Where there's no trouble or sorrow.""")

add('136', 'While beauty and youth are in their full prime',
"""While beauty and youth are in their full prime,
And folly and fashion affect our whole time;
Oh, let not the phantom our wishes engage;
Let's live so in youth that we blush not in age.""",
"""I sigh not for beauty, nor languish for wealth,
But grant me, kind Providence, virtue and health;
Then, richer than kings, and far happier than they,
My days shall pass swiftly and sweetly away.""",
"""The vain and the young may attend us a while,
But let not their flatt'ry our prudence beguile.
Let's covet those charms that shall never decay,
Nor listen to all that deceivers can say.""")

add('284', 'The Lord into His garden comes',
"""The Lord into His garden comes,
The spices yield a rich perfume,
The lilies grow and thrive,
The lilies grow and thrive;
Refreshing show'rs of grace divine,
From Jesus flow to ev'ry vine,
And make the dead revive,
And make the dead revive.""",
"""Come, brethren, you who love the Lord,
Who taste the sweetness of His word,
In Jesus' word go on,
In Jesus' word go on;
Our troubles and our trials here
Will only make us richer there
When we arrive at home,
When we arrive at home.""")

add('479', "Let the high heav'ns your songs invite",
"""Let the high heav'ns your songs invite,
These spacious fields of brilliant light,
Where sun and moon and planets roll,
And stars that glow from pole to pole.""",
"""Sun, moon and stars convey Thy praise
Round the whole earth and never stand,
So when Thy truth began its race,
It touched and glanced on ev'ry hand.""")

add('296', "Behold the love, the gen'rous love",
"""Behold the love, the gen'rous love
That holy David shows!
Behold his kind compassion move
For his afflicted foes!
When they are sick, his soul complains,
And seems to feel the smart;
The spirit of the gospel reigns,
And melts his pious heart.""",
"""How did his flowing tears condole
As for a brother dead!
And fasting, mortified his soul,
While for their lives he prayed.
They groaned and cursed him on their bed,
Yet still he pleads and mourns;
And double blessings on his head
The righteous Lord returns.""",
"""O glorious type of heav'nly grace!
Thus Christ the Lord appears;
While sinners curse, the Savior prays,
And pities them with tears.
He the true David, Israel's King,
Blessed and beloved of God,
To save us rebels dead in sin,
Paid His own dearest blood.""")

add('546', 'My God, the spring of all my joys',
"""My God, the spring of all my joys,
The life of my delights,
The glory of my brightest days,
And comfort of my nights.""",
"""In darkest shades if He appears,
My dawning is begun;
He is my soul's sweet morning star,
And He's my rising sun.""")

add('462', 'What shall I do, shall I lie down',
"""What shall I do, shall I lie down
And sink in deep despair?
Will He forever wear a frown
Nor hear my feeble prayer?
No, He will put His strength in me;
He knows the way I've strolled;
And when I'm tried sufficiently,
I shall come forth as gold.""",
"""When I can read my title clear
To mansions in the sky,
I'll bid farewell to ev'ry fear
And wipe my weeping eyes.
When we've been there ten thousand years,
Bright shining as the sun,
We've no less days to sing God's praise
Than when we first begun.""")

add('172', 'Wake, all ye soaring throngs, and sing',
"""Wake, all ye soaring throngs, and sing,
Ye cheerful warblers of the spring,
Harmonious anthems raise
To Him who shaped your finer mold,
Who tipped your glitt'ring wings with gold,
And tuned your voice to praise.""")

# 174: PETERSBURG, concluded at the top of p. 175.
add('174', 'Thus saith the high and lofty One',
"""Thus saith the high and lofty One:
I sit upon my holy throne,
My name is God, I dwell on high,
Dwell in my own eternity.
But I descend to worlds below,
On earth I have a mansion, too,
The humble spirit and contrite
Is an abode of my delight.""")

add('181', 'Death, like an overflowing stream',
"""Death, like an overflowing stream,
Sweeps us away; our life's a dream,
An empty tale, a morning flow'r,
Cut down and withered in an hour.""",
"""Our age to seventy years is set,
How short the time, how frail the state!
And if to eighty we arrive,
We rather sigh and groan than live.""")

# 240: CHRISTIAN SONG, concluded on p. 241 (restored 2026-11-26).
add('240', 'Mine eyes are now closing to rest',
"""Mine eyes are now closing to rest,
My body must soon be removed,
And mold'ring, lie buried in dust,
No more to be envied or loved.
Ah! what is this drawing my breath,
And stealing my senses away?
O tell me, my soul, is it death,
Releasing me kindly from clay?
Now mounting, my soul shall descry
The regions of pleasure and love;
My spirit triumphant shall fly,
And dwell with my Savior above.""")

add('152', 'Shepherds, rejoice! lift up your eyes',
"""Shepherds, rejoice! lift up your eyes,
And send your fears away,
News from the regions of the skies,
A Savior's born today.
Jesus, the God whom angels fear,
Comes down to dwell with you,
Today He makes His entrance here,
But not as monarchs do.""",
"""No gold nor purple swaddling bands,
Nor royal shining things,
A manger for His cradle stands,
And holds the King of kings.
Go, shepherd, where the infant lies,
And see His humble throne;
The tears of joy in all your eyes,
Go, shepherd, kiss the Son.""",
"""Thus Gabriel sang and straight abound
The heav'nly armies throng,
They tune their harps to softly sound,
And thus conclude their song.
Glory to God who reigns above,
Let peace surround the earth,
Mortals shall know their Maker's love
At their Redeemer's birth.""")

add('269', 'Lord, when Thou didst ascend on high',
"""Lord, when Thou didst ascend on high,
Ten thousand angels filled the sky;
Those heav'nly guards around Thee wait,
Like chariots that attend Thy state.""")

add('137', "No more beneath th'oppressive hand",
"""No more beneath th'oppressive hand
Of tyranny we groan;
Behold the smiling, happy land
That freedom calls her own.""")

add('184', 'Before the rosy dawn of day',
"""Before the rosy dawn of day,
To Thee, my God, I'll sing;
Awake, my soft and tuneful lyre,
Awake each charming string.
Awake, and let Thy flowing strains
Glide through the midnight air,
While high amidst the silent orb,
The silver moon rolls clear.""")

add('186', "While shepherds watch'd their flocks by night",
"""While shepherds watch'd their flocks by night,
All seated on the ground,
The angel of the Lord came down,
And glory shone around.""",
"""All glory be to God on high,
And to the earth be peace;
Good will henceforth from heav'n to men
Begin and never cease.""")

add('461', 'While shepherds watched their flocks by night',
"""While shepherds watched their flocks by night,
All seated on the ground,
The angel of the Lord came down,
And glory shone around.
On this day is born to you
A Savior meek and mild;
Haste ye all to Bethlehem
And kneel before the Child.""",
"""Lay down your crooks and quit your flocks,
To Bethlehem repair,
And let your wand'ring steps be squared
By yonder shining star.
Seek ye not in palaces,
Nor regal curtains draw,
Search the stable, see your God
Extended on the straw.""")

add('185', 'Farewell, farewell, farewell, my friends, I must be gone',
"""Farewell, farewell, farewell, my friends, I must be gone;
I have no home or stay with you;
I'll take my staff and travel on
Till I a better world can view.""",
"""CHORUS:I'll march to Canaan's land,
I'll land on Canaan's shore,
Where pleasures never end,
And troubles come no more.
Farewell, farewell, farewell, my loving friends, farewell.""",
"""Farewell, farewell, farewell, my friends, time rolls along
Nor waits for mortal cares or bliss;
I'll leave you here and travel on
Till I arrive where Jesus is.""",
"""Farewell, farewell, farewell, dear brethren in the Lord,
To you I'm bound with cords of love;
But we believe His gracious Word,
We all ere long shall meet above.""")

add('395', 'O for a thousand tongues to sing',
"""O for a thousand tongues to sing
My great Redeemer's praise;
The glories of my God and King,
The triumphs of His grace.
My gracious Master and my God,
Assist me to proclaim,
To spread thru all the earth abroad
The honor of Thy name.""",
"""Jesus, the name that charms our fears,
That bids our sorrows cease;
'Tis music in the sinner's ears,
'Tis life and health and peace.
He breaks the pow'r of cancelled sin,
He sets the pris'ner free;
His blood can make the foulest clean,
His blood availed for me.""")

add('134', 'A few more days on earth to spend',
"""A few more days on earth to spend,
And all my toils and cares shall end,
And I shall see my God and friend,
And praise His name on high.
No more to sigh or shed a tear,
No more to suffer pain or fear;
But God, and Christ, and heav'n appear
Unto the raptured eyes.""",
"""Then, O, my soul, despond no more:
The storms of life will soon be o'er,
And I shall find the peaceful shore
Of everlasting rest.
O happy day! O joyful hour!
When, freed from earth, my soul shall tow'r
Beyond the reach of Satan's pow'r,
To be forever blest.""",
"""To earthly cares I bid farewell,
And triumph over death and hell,
And go where saints and angels dwell,
To praise th'Eternal Three.
I'll join with those who've gone before,
Who sing and shout, their suff'rings o'er,
Where pain and parting are no more,
To all eternity.""")

add('430', "Behold the love, the gen'rous love",
"""Behold the love, the gen'rous love,
That holy David shows,
Behold his kind compassion move
For his afflicted foes.
When they are sick, his soul complains,
And seems to feel the smart;
The spirit of the gospel reigns,
And melts his pious heart.""")

# 161: verse 2's last line is printed as the same "And feel in the presence of Jesus at home."
add('161', "'Mid scenes of confusion and creature complaints",
"""'Mid scenes of confusion and creature complaints,
How sweet to my soul is communion with saints;
To find at the banquet of mercy there's room,
And feel in the presence of Jesus at home.""",
"""CHORUS:Home, home, sweet, sweet home;
Prepare me, dear Savior, for glory, my home.""",
"""Sweet bonds that unite all the children of peace,
And thrice precious Jesus, whose love cannot cease;
Though oft from Thy presence in sadness I roam,
And feel in the presence of Jesus at home.""",
"""I sigh from this body of sin to be free,
Which hinders my joy and communion with Thee;
Though now my temptations like billows may foam,
All, all will be peace when I'm with Thee at home.""")

add('473', 'Rejoice! the Lord is King',
"""Rejoice! the Lord is King:
Your Lord and King adore!
Mortals, give thanks and sing,
And triumph evermore:
Lift up your heart, lift up your voice!
Rejoice, again I say, rejoice!""",
"""Rejoice in glorious hope!
Jesus the Judge shall come
And take His servants up
To their eternal home:
We soon shall hear the angel's voice,
The trump of God shall sound: Rejoice!""")

add('486', 'That man is blessed who stands in awe',
"""That man is blessed who stands in awe
Of God and loves His sacred law.
His seed on earth shall be renowned,
And with successive honors crowned.
His house the seat of wealth shall be,
An unexhausted treasury.""")

add('315', "Within Thy circling pow'r I stand",
"""Within Thy circling pow'r I stand;
On ev'ry side I find Thy hand;
Awake, asleep, at home, abroad,
I am surrounded still with God.""",
"""Lord, Thou hast searched and seen me through;
Thine eye commands with piercing view
My rising and my resting hours,
My heart and flesh with all their pow'rs.""")

add('478', 'God moves in a mysterious way',
"""God moves in a mysterious way
His wonders to perform;
He plants His footsteps in the sea
And rides upon the storm.
In darkest night when He appears
My sorrows will be gone,
He is my soul's sweet morning star,
And He's my rising sun.""",
"""He forms the sinful man anew,
Subdues the love of sin;
He takes away the heart of stone
And plants His grace within.
He came from Heav'n our souls to save,
Applies redeeming blood,
Bids all our guilt and fears removed,
Leaves us at peace with God.""")

# 413: THE LOVED ONES, concluded at the top of p. 414.
add('413', 'Be kind to thy father, for when thou wert young',
"""Be kind to thy father, for when thou wert young,
Who loved thee so fondly as he?
He caught the first accent that fell from thy tongue,
And joined in thy innocent glee.
Be kind to thy father, for now he is old,
His locks intermingled with grey;
His footsteps are feeble, once fearless and bold,
Thy father is passing away.""")

add('416', "I'll sing my Savior's grace",
"""I'll sing my Savior's grace,
And His sweet name I'll praise,
While in this land of sorrow I remain.
My sorrows soon shall end,
And then my soul ascend,
Where freed from trouble, sorrow, sin, and pain.""",
"""But oh, and shall I then
Behold the friend of men,
The man who suffered, bled, and died for me:
Who bore my load of sin,
And sorrow, grief, and pain
To make me happy and to set me free.""")

# 330b: FELLOWSHIP, lower half of p. 330 (upper half is another song).
add('330b', 'Blest be the tie that binds',
"""Blest be the tie that binds
Our hearts in Christian love;
The fellowship of kindred minds
Is like to that above.""",
"""We share our mutual woes,
Our mutual burdens bear,
And often for each other flows
The sympathizing tear.""",
"""When we asunder part,
It gives us inward pain,
But we shall still be joined in heart,
And hope to meet again.""")

add('457', 'I am a poor, wayfaring stranger',
"""I am a poor, wayfaring stranger,
While journ'ying thru this world of woe,
Yet there's no sickness, toil nor danger,
In that bright land to which I go.
I'm going there to see my Father,
I'm going there no more to roam;
I'm only going over Jordan,
I'm only going over home.""",
"""I know dark clouds will gather o'er me,
I know my way is rough and steep;
Yet beaut'ous fields lie just before me,
Where God's redeemed their vigils keep.
I'm going there to see my Mother,
She said she'd meet me when I come;
I'm only going over Jordan,
I'm only going over home.""",
"""I want to wear a crown of glory,
When I get home to that good land;
I want to shout salvation's story,
In concert with the blood-washed band.
I'm going there to meet my Savior,
To sing His praise forevermore;
I'm only going over Jordan,
I'm only going over home.""")

add('408', 'They crucified the Savior',
"""They crucified the Savior,
They crucified the Savior,
They crucified the Savior,
And nailed Him to the cross;
He arose, He arose, He arose,
And ascended in a cloud.""",
"""See, Mary comes a-weeping,
See, Mary comes a-weeping,
See, Mary comes a-weeping,
To see where He was laid;
He arose, He arose, He arose,
And ascended in a cloud.""")

# 564: ZION, concluded at the top of p. 565.
add('564', "While trav'ling down life's weary road",
"""While trav'ling down life's weary road
Of troubles and despair,
We sometimes long for peace and joy
That waits God's children there.
No pain nor death will we see there
On that delightful shore,
But all will be peace, joy, and love
With Christ forevermore.""")

# 436: MORNING SUN, concluded at the top of p. 437. Book: "blooming cheeks" (cf. #404 "glowing").
add('436', 'Youth, like the spring, will soon be gone',
"""Youth, like the spring, will soon be gone,
By fleeting time or conqu'ring death;
Your morning sun may set at noon,
And leave you ever in the dark.
Your sparkling eyes and blooming cheeks
Must wither like the blasted rose;
The coffin, earth, and winding sheet
Will soon your active limbs enclose.""")

# 493: AMANDA RAY, lower half of the page.
add('493', 'I know I love Thee better, Lord',
"""I know I love Thee better, Lord,
Than any earthly joy;
For Thou hast given me sweet peace,
That nothing can destroy.""",
"""O Savior, precious Savior mine,
What will the future be;
If such a life of joy can crown
Our walk on earth with Thee?""")

# 220: MOUNT ZION (First), concluded on p. 221 (restored 2026-11-26).
add('220', 'The hill of Zion yields',
"""The hill of Zion yields
A thousand sacred sweets
Before we reach the heav'nly fields,
Or walk the golden streets.
Then let your songs abound,
And ev'ry tear be dry;
We're marching through Immanuel's ground
To fairer worlds on high.""")

# 242: ODE ON SCIENCE, pp. 242-244 (243-244 restored 2026-11-26).
add('242', 'The morning sun shines from the east',
"""The morning sun shines from the east,
And spreads his glories to the west,
All nations with his beams are blest,
Where'er the radiant light appears.
So science spreads her lucid ray
O'er lands which long in darkness lay;
She visits fair Columbia,
And sets her sons among the stars.
Fair freedom her attendant waits,
To bless the portals of her gates,
To crown the young and rising states
With laurels of immortal day.
The British yoke, the Gallic chain,
Was urged upon our necks in vain;
All haughty tyrants we disdain,
And shout, Long live America!""")

add('397', 'There is a fountain filled with blood',
"""There is a fountain filled with blood,
Drawn from Immanuel's veins;
And sinners plunged beneath that flood,
Lose all their guilty stains.
The dying thief rejoiced to see
That fountain in his day;
And there may I, tho' vile as he,
Wash all my sins away.""",
"""E'er since by faith I saw the stream,
Thy flowing wounds supply,
Redeeming love has been my theme,
And shall be till I die.
Then in a nobler, sweeter song,
I'll sing Thy pow'r to save;
When this poor lisping, stamm'ring tongue
Lies silent in the grave.""")

add('150', 'How pleased and blest was I',
"""How pleased and blest was I,
To hear the people cry,
"Come, let us seek our God today."
Yes, with a cheerful zeal,
We haste to Zion's hill,
And there our vows and honors pay.""",
"""May peace attend Thy gate,
And joy within Thee wait,
To bless the soul of ev'ry guest;
The man that seeks Thy peace,
And wishes Thine increase,
A thousand blessings on him rest.""")

add('403', 'How happy are the souls above',
"""How happy are the souls above,
From sin and sorrow free;
With Jesus they are now at rest,
And all His glory see.""")

add('496', 'Convinced as a sinner, to Jesus I come',
"""Convinced as a sinner, to Jesus I come,
Informed by the gospel for such there is room;
O'erwhelmed with sorrows for sin I will cry,
Lead me to the rock that is higher than I,
Higher than I, higher than I,
Lead me to the rock that is higher than I.""",
"""When sorely afflicted and ready to faint,
Before my Redeemer I'll spread my complaint;
'Mid storms and distresses my soul shall rely
On Jesus, the rock that is higher than I,
Higher than I, higher than I,
Lead me to the rock that is higher than I.""",
"""'Tis there with the chosen of Jesus, I long
To dwell and eternally join in the song,
And praising and blessings, with angels on high,
It's Jesus, the rock that is higher than I,
Higher than I, higher than I,
Lead me to the rock that is higher than I.""")

# 266: the book prints "Or sing in endless night" — kept.
add('266', 'My days, my weeks, my months, my years',
"""My days, my weeks, my months, my years,
Fly rapid as the whirling spheres,
Around the steady pole.
Time, like the tide, its motion keeps,
And I must launch thro' endless deeps,
Where endless ages roll.""",
"""The grave is near the cradle seen,
How swift the moments pass between,
And whisper as they fly,
Unthinking man, remember this,
Though fond of sublunary bliss,
That you must groan and die.""",
"""My soul, attend the solemn call,
Thine earthly tent must shortly fall,
And thou must take thy flight
Beyond the vast expansive blue,
To sing above, as angels do,
Or sing in endless night.""")

add('447', 'When I survey the wondrous cross',
"""When I survey the wondrous cross
On which the Prince of glory died,
My richest gain I count but loss,
And pour contempt on all my pride.
Forbid it, Lord, that I should boast,
Save in the death of Christ, my God:
All the vain things that charm me most,
I sacrifice them to His blood.""",
"""See, from His head, His hands, His feet,
Sorrow and love flow mingled down!
Did e'er such love and sorrow meet,
Or thorns compose so rich a crown.
Were the whole realm of nature mine,
That were a present far too small:
Love so amazing, so divine,
Demands my soul, my life, my all.""")

add('349', 'Must Jesus bear the cross alone',
"""Must Jesus bear the cross alone,
And all the world go free?
No, there's a cross for ev'ryone,
And there's a cross for me.""",
"""The consecrated cross I'll bear
Till death shall set me free,
And then go home my crown to wear,
For there's a crown for me.""")

add('157', 'See how the wicked kingdom',
"""See how the wicked kingdom
Is falling ev'ry day!
And still our blessed Jesus
Is winning souls away;
But oh, how I am tempted,
No mortal tongue can tell!
So often I'm surrounded
With enemies from hell.""",
"""With weeping and with praying,
My Jesus I have found,
To crucify old nature,
And make His grace abound.
Dear children, don't be weary,
But march on in the way;
For Jesus will stand by you,
And be your guard and stay.""",
"""If sinners will serve Satan,
And join with one accord,
Dear brethren, as for my part,
I'm bound to serve the Lord;
And if you will go with me,
Pray give to me your hand,
And we'll march on together,
Unto the promised land.""")

add('223', 'Hither, ye faithful, haste with songs of triumph',
"""Hither, ye faithful, haste with songs of triumph,
To Bethlehem haste, the Lord of life to meet;
To you this day is born a Prince and Savior;
O come, and let us worship, O come and let us worship,
O come, and let us worship at His feet.""",
"""Shout His almighty name, ye choirs of angels,
And let the celestial courts His praise repeat;
Unto our God be glory in the highest,
O come, and let us worship, O come and let us worship,
O come, and let us worship at His feet.""")

add('423', 'Should earth against my soul engage',
"""Should earth against my soul engage,
And fiery darts be hurled,
Then I can smile at Satan's rage,
And face a frowning world.""")

add('159', 'What wondrous love is this, oh my soul!',
"""What wondrous love is this! oh, my soul! oh, my soul!
What wondrous love is this! oh, my soul!
What wondrous love is this
That caused the Lord of bliss
To bear the dreadful curse for my soul, for my soul,
To bear the dreadful curse for my soul.""",
"""When I was sinking down, sinking down, sinking down,
When I was sinking down, sinking down,
When I was sinking down
Beneath God's righteous frown,
Christ laid aside His crown for my soul, for my soul,
Christ laid aside His crown for my soul.""",
"""To God and to the Lamb I will sing, I will sing,
To God and to the Lamb I will sing;
To God and to the Lamb,
Who is the great I Am,
While millions join the theme, I will sing, I will sing,
While millions join the theme, I will sing.""",
"""And when from death I'm free, I'll sing on, I'll sing on,
And when from death I'm free, I'll sing on;
And when from death I'm free,
I'll sing and joyful be,
Throughout eternity I'll sing on, I'll sing on,
Throughout eternity I'll sing on.""")

add('273', "If angels sung a Savior's birth",
"""If angels sung a Savior's birth,
On that auspicious morn,
We well may imitate their mirth,
Now He again is born.""")

# 198: GREEN STREET, concluded on p. 199 (restored 2026-11-26).
add('198', "All hail the pow'r of Jesus' name!",
"""All hail the pow'r of Jesus' name!
Let angels prostrate fall;
Bring forth the royal diadem,
And crown Him Lord of all,
And crown Him, crown Him, crown Him, crown Him,
Crown Him Lord of all.""")

add('314', "All hail the pow'r of Jesus' name",
"""All hail the pow'r of Jesus' name,
Let angels prostrate fall;
Bring forth the royal diadem,
And crown Him Lord of all.""",
"""Ye chosen seed of Israel's race,
A remnant weak and small,
Hail Him who saves you by His grace,
And crown Him Lord of all.""")

add('485', "All hail the pow'r of Jesus' name!",
"""All hail the pow'r of Jesus' name!
Let angels prostrate fall;""",
"""CHORUS:Bring forth the royal diadem,
And crown Him Lord of all.""",
"""His mercy and His righteousness
Let heav'n and earth proclaim;""")

add('148', "Glor'ous things of thee are spoken",
"""Glor'ous things of thee are spoken,
Zion, city of our God!
He whose word can ne'er be broken
Formed thee for His own abode.""",
"""CHORUS:On the Rock of Ages founded,
Who can shake thy sure repose?
With salvation's wall surrounded,
Thou mayst smile at all thy foes.""",
"""Round her habitation hov'ring,
See the cloud and fire appear,
For a glory and a cov'ring,
Showing that the Lord is near.""")

# 492: INVOCATION (Second), concluded at the top of p. 493.
add('492', "Arise, my soul, my joyful pow'rs",
"""Arise, my soul, my joyful pow'rs,
And triumph in my God;
Awake, my voice, and loud proclaim His work,
And let all tunes of pleasure sing;
Loud hallelujahs shall address
The honors of her King.""")

add('481', 'Come, we that love the Lord',
"""Come, we that love the Lord,
And let our joys be known;
Join in a song with sweet accord,
And thus surround the throne.""",
"""Let those refuse to sing
Who never knew our God;
But children of the heav'nly King
May speak their joys abroad.""",
"""Then let our songs abound,
And ev'ry tear be dry;
We're marching thro' Immanuel's ground
To fairer worlds on high.""")

# 342: THE OLD-FASHIONED BIBLE, concluded on p. 343 (restored 2026-11-26).
add('342', 'How painfully pleasing the fond recollection',
"""How painfully pleasing the fond recollection
Of youthful connection and innocent joy;
While blessed with parental advice and affection,
Surrounded with mercy and peace from on high.
I still view the chairs of my father and mother,
Their offspring, as seated and ranged on each hand;
And the richest of books, which excels ev'ry other,
The family Bible that lay on the stand!
The old-fashion'd Bible, the dear, blessed Bible!
The family Bible that lay on the stand!""",
"""My parents, though dear, are safe landed in glory,
Escaped to the mansions of heavenly rest,
Where seraphs and angels repeat the glad story
Of Jesus' great mercy to sinners confessed.
They range the bless'd fields on the banks of the river,
Surveying the breadth of Immanuel's land;
And they love Him and praise Him forever and ever,
The family Bible that lay on the stand!
The old-fashion'd Bible, the dear, blessed Bible!
The family Bible that lay on the stand!""")

# 437: SIDNEY, lower half of p. 437 (upper half concludes MORNING SUN). D.C. form, one stanza.
add('437', 'My Shepherd will supply my need',
"""My Shepherd will supply my need,
Jehovah is His name;
In pastures green He leads me on,
Beside the living stream.
With loving kindness Thou hast drawn
My wand'ring heart to Thee;
With kind compassion send me on
To all eternity.""")

add('477', 'Holy Lord, we worship Thee',
"""Holy Lord, we worship Thee,
Thine are we eternally,
Yielded in Thy presence bow,
Let us share Thy favor now.""",
"""CHORUS:Holy Lord, holy Lord,
We have met in sweet accord;
As we bow before Thy shrine,
Make us, Savior, wholly Thine.""",
"""God of glory, pow'r and grace,
Dying for the human race,
May we heed Thy service call
Till the ev'ning shadows fall.""")

# 355: ANTHEM ON THE SAVIOR, pp. 355-357 (356-357 restored 2026-11-26). Prose anthem.
add('355', 'My friends, come listen awhile',
"""My friends, come listen awhile,
And I will tell you a story
About our loving Savior.
He came of low estate,
Was rejected by His own,
Was born of the Virgin Mary,
And was cradled in a manger.
The next we hear of this blessed Savior,
He was going about doing good,
And teaching the people righteousness;
And for this He was condemned to die,
To which He consented,
And in the act of dying gave up the ghost,
And said, It is finished!
Then He was buried,
And the third day, He rose from the grave,
A triumphant Conqueror,
And ascended to mansions on high,
And is now exalted a Prince and a Savior,
And grants repentance unto men.
Then let us praise Him,
Magnify and adore,
World without end. Amen.""")

add('135', "Come, Thou Fount of ev'ry blessing",
"""Come, Thou Fount of ev'ry blessing,
Tune my heart to sing Thy grace;
Streams of mercy, never ceasing,
Call for songs of loudest praise.
Teach me some melodious sonnet,
Sung by flaming tongues above;
Praise the mount—I'm fixed upon it—
Mount of Thy redeeming love!""",
"""Here I raise my Ebenezer,
Hither by Thy help I'm come;
And I hope, by Thy good pleasure,
Safely to arrive at home.
Jesus sought me when a stranger,
Wand'ring from the fold of God;
He, to rescue me from danger,
Interposed His precious blood.""")

# 145a: WARRENTON, upper half of p. 145. Book prints lowercase "thou"/"thy" in v1.
add('145a', "Come, thou fount of ev'ry blessing",
"""Come, thou fount of ev'ry blessing,
Tune my heart to sing thy grace;
Streams of mercy never ceasing,
Call for songs of loudest praise.""",
"""CHORUS:I am bound for the kingdom,
Will you go to glory with me?
Hallelujah, praise the Lord.""",
"""Oh, to grace how great a debtor
Daily I'm constrained to be!
Let that grace, Lord, like a fetter,
Bind my wand'ring heart to Thee.""",
"""Prone to wander, Lord, I feel it,
Prone to leave the God I love;
Here's my heart, Lord, take and seal it,
Seal it for Thy courts above.""")

# ---- batch 38 (2026-12-03): the last 9 ----
add('154', "Come, Thou Fount of ev'ry blessing",
"""Come, Thou Fount of ev'ry blessing,
Tune my heart to sing Thy grace;
Streams of mercy, never ceasing,
Call for songs of loudest praise.""",
"""CHORUS:There is rest for the weary,
There is rest for the weary,
There is rest for the weary,
There is rest for you.""",
"""Here I'll raise my Ebenezer,
Hither by Thy help I'm come;
And I hope, by Thy good pleasure,
Safely to arrive at home.""")

# 312b: RESTORATION (First), lower half of p. 312.
add('312b', "Come, thou fount of ev'ry blessing",
"""Come, thou fount of ev'ry blessing,
Tune my heart to sing thy grace;
Streams of mercy never ceasing,
Call for songs of loudest praise.""",
"""CHORUS:I will rise and go to Jesus,
He'll embrace me in His arms;
In the arms of my dear Savior,
O there are ten thousand charms.""",
"""Teach me some melodious sonnet,
Sung by flaming tongues above;
Praise the mount—O fix me on it—
Mount of God's unchanging love.""")

add('333', "Come, thou fount of ev'ry blessing",
"""Come, thou fount of ev'ry blessing,
Tune my heart to sing Thy grace;
Streams of mercy never ceasing,
Call for songs of loudest praise.""",
"""CHORUS:Bless the Lord, O my soul!
Praise the Lord, O my brother!
Shout and sing, O my sister!
Give Him glory, O my father!
And rejoice, O my mother!
And we'll travel on together,
And we'll join heart and hands for Canaan.""",
"""Teach me some melodious sonnet,
Sung by flaming tongues above;
Praise the mount, oh, fix me on it,
Mount of God's unchanging love.""",
"""O, to grace how great a debtor
Daily I'm constrained to be!
Let that grace, Lord, like a fetter,
Bind my wand'ring heart to Thee.""")

# 378a: HEAVENLY PORT, upper half of p. 378.
add('378a', "On Jordan's stormy banks I stand",
"""On Jordan's stormy banks I stand,
And cast a wishful eye,
To Canaan's fair and happy land,
Where my possessions lie.""",
"""CHORUS:We'll stem the storm, it won't be long,
The heav'nly port is nigh,
We'll stem the storm, it won't be long,
We'll anchor by and by.""",
"""When shall I reach that happy place,
And be forever blest?
When shall I see my Father's face,
And in His bosom rest?""")

add('439', "On Jordan's stormy banks I stand",
"""On Jordan's stormy banks I stand,
And cast a wishful eye
To Canaan's fair and happy land
Where my possessions lie.
O the transporting, rapturous scene
That rises to my sight!
Sweet fields arrayed in living green
And rivers of delight.""")

# 442: NEW JORDAN, runs onto p. 443 ("Concluded").
add('442', "On Jordan's stormy banks I stand",
"""On Jordan's stormy banks I stand,
And cast a wishful eye,
To Canaan's fair and happy land,
Where my possessions lie.
O the transporting, rap'trous scene
That rises to my sight!
Sweet fields arrayed in living green,
And rivers of delight.""",
"""There gen'rous fruits that never fail,
On trees immortal grow;
There rocks and hills and brooks, and vales,
With milk and honey flow.
All o'er those wide, extended plains
Shines one eternal day,
There God the Son forever reigns,
And scatters night away.""")

add('291', "The Lord descended from above",
"""The Lord descended from above,
And bowed the heav'ns most high;
And underneath His feet He cast
The darkness of the sky.
On cherubs and on cherubims,
Full royally He rode,
And on the wings of mighty winds,
Came flying all abroad.""")

add('180', "In vain we lavish out our lives",
"""In vain we lavish out our lives,
To gather empty wind;
The choicest blessings earth can yield
Will starve a hungry mind.
Come, and the Lord shall feed our souls
With more substantial meat,
With such as saints in glory love,
With such as angels eat.""")

add('506', "When Noah with his favored few",
"""When Noah with his favored few
Was ordered to embark,
Eight human souls, a little crew,
Entered on board his ark.
Jehovah shut them in,
The waters rage, the billows roar;
The Lord has shut them in,
The waters rage, the billows roar;
Jehovah shut them in.""")

# ---- batch 39 (2026-12-03): scrambled hymnary-style dumps found by scripts/hymnal-health.py ----
# 192: the bass line ends "…from shore to shore Till"; the closing words are Watts's and are cut at the page edge.
add('192', "From all that dwell below the skies",
"""From all that dwell below the skies,
Let the Creator's praise arise;
Let the Redeemer's name be sung,
Thro' ev'ry land, by ev'ry tongue.""",
"""Eternal are Thy mercies, Lord,
Eternal truth attends Thy Word;
Thy praise shall sound from shore to shore,
Till suns shall rise and set no more.""")

add('276', "From all that dwell below the skies",
"""From all that dwell below the skies,
Let the Redeemer's praise arise:
Let the Redeemer's name be sung
Through ev'ry land by ev'ry tongue.""")

add('377', "From all that dwell below the skies",
"""From all that dwell below the skies,
Let the Creator's praise arise;
Let the Redeemer's name be sung
Thru ev'ry land, by ev'ry tongue.""",
"""Eternal are Thy mercies, Lord,
Eternal truth attends Thy word;
Thy praise shall sound from shore to shore,
Till suns shall rise and set no more.""")

add('290', "Alas! and did my Savior bleed?",
"""Alas! and did my Savior bleed?
Alas! and did my Savior bleed?
Alas! and did my Savior bleed?
And did my Sov'reign die?""",
"""CHORUS:I have but one more river to cross,
I have but one more river to cross,
I have but one more river to cross,
And then I'll be at rest.""",
"""Would He devote His sacred head,
Would He devote His sacred head,
Would He devote His sacred head
For such a worm as I?""")

add('310', "Alas and did my Savior bleed!",
"""Alas and did my Savior bleed!
And did my Sov'reign die!
Would He devote that sacred head
For such a worm as I?""",
"""CHORUS:Oh, come, sinner, you will hear
The Savior say, "Weep not for me,"
See the Savior on the cross!
Oh, sinner, hear Him cry,
"Eloi, Eloi, Lama Sabacthani!\"""",
"""Thus might I hide my blushing face,
While His dear cross appears;
Dissolve my heart in thankfulness,
And melt mine eyes to tears.""",
"""But drops of grief can ne'er repay
The debt of love I owe;
Here, Lord, I give myself away,
'Tis all that I can do.""")

add('375', "Alas and did my Savior bleed",
"""Alas and did my Savior bleed,
And did my sov'reign die?
Would He devote that sacred head
For such a worm as I?""",
"""CHORUS:O who is like Jesus?
Hallelujah, Praise ye the Lord;
There's none like Jesus, hallelujah,
Love and serve the Lord.""")

add('309', "Am I a soldier of the cross",
"""Am I a soldier of the cross,
A foll'wer of the Lamb?
And shall I fear to own His cause,
Or blush to speak His name?""",
"""CHORUS:Oh, the Lamb, the living Lamb,
The Lamb of Calvary,
The Lamb that was slain, but lives again
To intercede for me.""",
"""Must I be carried to the skies
On flow'ry beds of ease,
While others fought to win the prize,
And sailed through bloody seas?""",
"""Are there no foes for me to face?
Must I not stem the flood?
Is this vile world a friend to grace
To help me on to God?""")

add('325', "Am I a soldier of the cross",
"""Am I a soldier of the cross,
A foll'wer of the Lamb,
And shall I fear to own His cause,
Or blush to speak His name?
Or blush to speak His name,
Or blush to speak His name,
And shall I fear to own His cause,
Or blush to speak His name?""")

# 513: JOYFUL runs over pp. 513-515; the chorus ends on p. 515 ("JOYFUL. Concluded").
add('513', "Am I a soldier of the cross",
"""Am I a soldier of the cross—
A foll'wer of the Lamb?
And shall I fear to own His cause,
Or blush to speak His name?
Must I be carried to the skies
On flow'ry beds of ease?
While others fought to win the prize,
And sailed through bloody seas.""",
"""CHORUS:Oh, that will be joyful, joyful, joyful,
Oh, that will be joyful to meet to part no more.
To meet to part no more
On Canaan's happy shore;
We all shall meet at Jesus' feet
With those who've gone before.""",
"""Are there no foes for me to face?
Must I not stem the flood?
Is this vile world a friend to grace,
To help me on to God?
Sure I must fight if I would reign;
Increase my courage, Lord;
I'll bear the toil, endure the pain,
Supported by Thy Word.""")

# 285b: LAND OF REST, lower half of p. 285.
add('285b', "O land of rest, for thee I sigh",
"""O land of rest, for thee I sigh,
When will the moments come?
When I shall lay my armor by,
And dwell with Christ at home?""")

add('390', "O land of rest, for thee I sigh",
"""O land of rest, for thee I sigh:
When will the moment come
When I shall lay my armor by,
And dwell in peace at home,
And dwell in peace at home.
When I shall lay my armor by,
And dwell in peace at home.""",
"""No tranquil joy on earth I know,
No peaceful, sheltering dome;
This world's a wilderness of woe,
This world is not my home,
O this is not my home.
This world's a wilderness of woe,
O this is not my home.""",
"""Our tears shall all be wiped away
When we have ceased to roam,
And we shall hear our Father say,
Come dwell with me at home,
Come dwell with me at home,
And we shall hear our Father say,
Come dwell with me at home.""")

add('336', "Our God, our help in ages past",
"""Our God, our help in ages past,
Our hope for years to come;
Our shelter from the stormy blast,
And our eternal home!""")

add('405', "Children of the heav'nly King",
"""Children of the heav'nly King,
As we journey, sweetly sing:
Sing your Savior's worthy praise,
Glor'ous in His works and ways;
Sing your Savior's worthy praise,
Glor'ous in His works and ways.""",
"""Fear not, brethren; joyful stand
On the borders of your land;
Jesus Christ, your Father's Son,
Bids you undismayed go on;
Jesus Christ, your Father's Son,
Bids you undismayed go on.""",
"""Lord, submissive make us go,
Gladly leaving all below;
Only Thou our leader be,
And we still will follow Thee;
Only Thou our leader be,
And we still will follow Thee.""")

add('407', "My span of life will soon be gone",
"""My span of life will soon be gone,
The passing moments say,
As length'ning shadows o'er the mead
Proclaim the close of day.
O that my heart might dwell aloof
From all created things,
And learn that wisdom from above,
Whence true contentment springs.""",
"""Ere first I drew this vital breath,
From nature's prison free,
Crosses in number, measure, weight,
Were written, Lord, for me.
But Thou my Shepherd, Friend, and Guide,
Hast led me kindly on,
Taught me to rest my fainting head
On Christ, "the Corner-stone".""")

# 471: THE SAVIOR'S NAME, lower half of p. 471 (the top is THE MERCY SEAT. Concluded).
add('471', "There is a name I love to hear",
"""There is a name I love to hear,
I love to sing its worth;
It sounds like music to mine ear,
The sweetest name on earth.""",
"""It bids my trembling soul rejoice,
And dries each rising tear;
It tells me in a small still voice
To trust and not to fear.""")

add('512', "When the sun, or the light, or the moon, or the stars",
"""When the sun, or the light, or the moon, or the stars
Be not darkened, or the clouds return after the rain,
or the silver cord be loosed,
Then shall the dust return to the earth as it was,
And the spirit shall return unto God who gave it.""")

add('566', "Thus far the Lord hath led me on",
"""Thus far the Lord hath led me on,
Thus far His pow'r prolonged my days;
And ev'ry ev'ning shall make known
Some fresh memorials of His grace.""",
"""Much of my time has run to waste,
And I, perhaps, am near my home.
But He forgives my follies past,
And gives me strength for days to come.""",
"""I lay my body down to sleep,
Peace is the pillow for my head,
While well-appointed angels keep
Their watchful stations 'round my bed.""")

add('370', "Jesus, I my cross have taken",
"""Jesus, I my cross have taken,
All to leave and follow Thee;
Naked, poor, despised, forsaken,
Thou, from hence, my all shall be.
Perish, ev'ry fond ambition,
All I've sought or hoped or known;
Yet how rich is my condition,
God and Heav'n is still my own.""",
"""Let the world despise and leave me;
They have left my Savior, too;
Human hearts and looks deceive me;
Thou art not, like them, untrue.
And while Thou shall smile upon me,
God of wisdom, love and might,
Foes may hate and friends disown me;
Show Thy face, and all is bright.""",
"""Man may trouble and distress me,
'Twill but drive me to Thy breast;
Life with trials hard may press me;
Heav'n will bring me sweeter rest.
O, 'tis not in grief to harm me,
While Thy love is left to me!
O 'twere not in joy to charm me,
Were that joy unmixed with Thee.""")

# 452: MARTIN, lower half of p. 452 (the top is MARY'S GRIEF AND JOY. Concluded).
add('452', "Jesus, Lover of my soul",
"""Jesus, Lover of my soul,
Let me to Thy bosom fly,
While the nearer waters roll,
While the tempest still is high!
Hide me, O my Savior, hide,
Till the storm of life is past;
Safe into the haven guide;
O receive my soul at last.""",
"""Other refuge have I none,
Hangs my helpless soul on Thee:
Leave, ah! leave me not alone,
Still support and comfort me;
All my trust on Thee is stayed,
All my help from Thee I bring,
Cover my defenseless head
With the shadow of Thy wing.""",
"""Wilt Thou not regard my call?
Wilt Thou not accept my prayer?
Lo! I faint, I sink, I fall,
Lo! on Thee I cast my care.
Reach me out Thy gracious hand,
While I of Thy strength receive,
Hoping against hope I stand,
Dying, and behold I live!""")

add('532', "In the cross of Christ I glory",
"""In the cross of Christ I glory,
Tow'ring o'er the wrecks of time;
All the light of sacred story
Gathers round its head sublime.
When the woes of life o'ertake me,
Hopes deceive and fears annoy;
Never shall the cross forsake me;
Lo! it glows with peace and joy.""",
"""When the sun of bliss is beaming
Light and love upon my way,
From the cross the radiance streaming
Adds more luster to the day.
Bane and blessing, pain and pleasure,
By the cross are satisfied;
Peace is there that knows no measure,
Joys that from all time abide.""")

add('550', "My God, the spring of all my joys",
"""My God, the spring of all my joys,
The life of my delight,
The glory of my brightest days,
And comfort of my nights.
In darkest shades if Thou appear,
My blissful dawning is begun,
Thou art my soul's bright morning star,
And Thou my rising sun.""")

# 271b: RESTORATION (Second), lower half of p. 271. The old entry held a six-stanza text from
# "The Hartford Selection of Hymns" (hymnary.org); the book prints one stanza.
add('271b', "How many years has man been driv'n",
"""How many years has man been driv'n,
Far off from happiness and heav'n;
When wilt Thou, gracious Lord, restore
Thy wand'ring church to roam no more?""")

add('393', "Jesus, my Shepherd, Friend, and Guide",
"""Jesus, my Shepherd, Friend, and Guide
Can dry my ev'ry tear;
Thy grace can raise my comforts high
And banish ev'ry fear;
Thy grace, how sweet the sound to me,
Thou art my all in all.""",
"""Dear Father, to Thy mercy seat,
My soul for shelter flies;
'Tis here I find a safe retreat
When storms and tempest rise;
He lives to bless me with His love,
And plead my cause above.""")

add('459', "Shed not a tear o'er your friend's early bier",
"""Shed not a tear o'er your friend's early bier,
When I am gone, When I am gone.
Smile when the slow tolling bell you shall hear,
When I am gone, When I am gone.
Weep not for me when you stand round my grave,
Think who has died His beloved to save,
Think of the crown all the ransomed shall wear,
When I am gone, I am gone.""")

# 507: SERMON ON THE MOUNT runs over pp. 507-509.
add('507', "And seeing the multitudes, He went",
"""And seeing, and seeing the multitudes, He went
Up into a mount; and when He was set,
His disciples came unto Him.
He opened His mouth, there blessings poured out
to the children about, and none were left out.
Blessed are the pure in heart,
for they shall see the kingdom of heav'n.
The meek He blessed with righteousness,
The weak, the dumb, the blind ones too,
will sing to His praise When we all reach home.""")

# ---- batch 40 (2026-12-03): songs whose ending is on a page shared with the next song ----
# 188: the old text was another book's version ("Harmonia Americana, 1791") with no stanza 2.
add('188', "The scattered clouds are fled at last",
"""The scattered clouds are fled at last,
The rain is gone, the winter's past;
The lovely vernal flow'rs appear,
The warbling choirs enchant our ear.
Now, with sweetly pensive moan,
Coos the turtle-dove alone,
Now with sweetly pensive moan;
Coos the turtle-dove alone.""",
"""The voice of my beloved sounds,
While o'er the mountain top he bounds;
He flies exulting o'er the hills,
And all my soul with transport fills.
Gently doth he chide my stay,
Rise, my soul, and come away,
Gently doth he chide my stay,
Rise, my soul, and come away.""")

# ---- batch 41 (2026-12-03): full-book OCR check (scratchpad hym/compare2.py) found missing/other text ----
add('47a', "Salvation, O the joyful sound!",
"""Salvation, O the joyful sound!
'Tis pleasure to our ears;
A sov'reign balm for ev'ry wound,
A cordial for our fears.""",
"""Buried in sorrow and in sin,
At hell's dark door we lay;
But we arise by grace divine
To see a heav'nly day.""",
"""Salvation! Let the echo fly
The spacious earth around:
While all the armies of the sky
Conspire to raise the sound.""")

# 132: the old entry was Watts's five-stanza hymn from another book; SH prints one stanza with this refrain.
add('132', "He dies! the friend of sinners dies!",
"""He dies! the friend of sinners dies!
And He died on the cross for sinners.
Lo! Salem's daughters weep around!
And He died on the cross for sinners.""",
"""CHORUS:I love my Lord, for He first loved me,
And He died on the cross for sinners.""")

add('138a', "Lord, when my raptured thought surveys",
"""Lord, when my raptured thought surveys
creation's beauties o'er,
All nature joins to teach Thy praise,
And bid my soul adore.""")

add('138b', "Frequent the day of God returns",
"""Frequent the day of God returns
To shed its quick'ning beams;
And yet how slow devotion burns,
How languid are its flames.""",
"""Increase, O Lord, our faith and hope,
And fit us to ascend,
Where the assembly ne'er breaks up,
And sabbaths never end.""",
"""There shall we join, and never tire,
To sing immortal lays;
And, with the bright seraphic choir,
Sound forth Immanuel's praise.""")

add('147a', "My God, my life, my love",
"""My God, my life, my love,
To Thee, to Thee I call;
I cannot live if Thou remove,
For Thou art all in all.""",
"""Thy shining grace can cheer
This dungeon where I dwell;
'Tis paradise when Thou art here,
If Thou depart, 'tis hell.""",
"""The smilings of Thy face,
How amiable they are;
'Tis heav'n to rest in Thine embrace,
And nowhere else but there.""",
"""To Thee, and Thee alone
The angels owe their bliss;
They sit around Thy gracious throne,
And dwell where Jesus is.""",
"""Not all the harps above
Can make a heav'nly place;
If God His residence remove,
Or but conceal His face.""")

add('163a', "He dies, the friend of sinners dies",
"""He dies, the friend of sinners dies,
Lo, Salem's daughters weep around;
A solemn darkness veils the skies,
A sudden trembling shakes the ground.""",
"""Ye saints approach! the anguish view
Of Him who groans beneath your load,
He gives His precious life for you,
For you He sheds His precious blood.""",
"""Here's love and grief beyond degree;
The Lord of glory dies for men;
But lo! what sudden joys we see!
Jesus, the dead revives again.""",
"""The rising God forsakes the tomb;
Up to His Father's court He flies,
Cherubic legions guard Him home,
And shout Him welcome to the skies.""")

add('163b', "Why do we mourn departing friends",
"""Why do we mourn departing friends,
Or shake at death's alarms?
'Tis but the voice that Jesus sends,
To call them to His arms.""",
"""Why should we tremble to convey
Their bodies to the tomb?
There the dear flesh of Jesus lay,
And vanished all the gloom.""",
"""Thence He arose, ascended high,
And showed our feet the way;
Up to the Lord our souls shall fly,
At the great rising day.""")

add('173', "Lord, in the morning Thou shalt hear",
"""Lord, in the morning Thou shalt hear
My voice ascending high:
To Thee will I direct my prayer,
To Thee lift up mine eye;
Up to the hills where Christ is gone
To plead for all His saints,
Presenting at His Father's throne
Our songs and our complaints.""",
"""Thou art a God before whose sight
The wicked shall not stand;
Sinners shall ne'er be Thy delight,
Nor dwell at Thy right hand;
But to Thy house will I resort,
To taste Thy mercies there;
Thy word into our minds instill,
And worship in Thy fear.""")

add('176a', "Farewell, vain world, I'm going home",
"""Farewell, vain world, I'm going home;
I belong to this band, hallelujah.
My Savior smiles and bids me come;
I belong to this band, hallelujah.""",
"""CHORUS:Hallelujah, hallelujah,
I belong to this band, hallelujah.""",
"""Sweet angels beckon me away;
I belong to this band, hallelujah.
To sing God's praise in endless day,
I belong to this band, hallelujah.""")

add('195', "How beauteous are their feet",
"""How beauteous are their feet
Who stand on Zion's hill;
Who bring salvation on their tongues,
And words of peace reveal!
How charming, charming is their voice;
How sweet the tidings are.
Zion, behold thy Savior King,
He reigns and triumphs here!""")

# 275a: the old text had the "loving kindness" refrain of other books; SH sets each line with "Halle, Hallelujah!".
add('275a', "Awake, my soul, to joyful lays",
"""Awake, my soul, to joyful lays,
Halle, Hallelujah!
And sing the great Redeemer's praise,
Halle, Hallelujah!
He justly claims a song from me,
Halle, Hallelujah!
His loving kindness, O how free!
Halle, Hallelujah!""",
"""He saw me ruined in the fall,
Halle, Hallelujah!
Yet loved me, notwithstanding all;
Halle, Hallelujah!
He saved me from my lost estate,
Halle, Hallelujah!
His loving kindness, O how great!
Halle, Hallelujah!""",
"""Tho' num'rous hosts of mighty foes,
Halle, Hallelujah!
Tho' earth and hell my way oppose,
Halle, Hallelujah!
He safely leads my soul along,
Halle, Hallelujah!
His loving kindness, O how strong!
Halle, Hallelujah!""")

# 278b: the old text was RAGAN's ("bound to die in the army"); TRAVELING PILGRIM has its own refrain.
add('278b', "Farewell, vain world, I'm going home",
"""Farewell, vain world, I'm going home,
Where there's no more stormy clouds to rise.
My Savior smiles and bids me come,
Where there's no more stormy clouds to rise.""",
"""CHORUS:To the land, to the land,
To the land I am bound,
Where there's no more stormy clouds to rise.""",
"""Sweet angels beckon me away,
Where there's no more stormy clouds to rise.
To sing God's praise in endless day,
Where there's no more stormy clouds to rise.""")

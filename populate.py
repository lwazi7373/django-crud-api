from accounts.models import CustomUser
from shows.models import Show, Genre, Actor, Season, Episode, Favorite, Rating
from datetime import date

# ==========================
# USERS
# ==========================
user1 = CustomUser.objects.create_user(username='john_doe', email='john.doe@email.com', password='password123')
user2 = CustomUser.objects.create_user(username='jane_smith', email='jane.smith@email.com', password='securepass456')

# ==========================
# GENRES
# ==========================
genre1 = Genre.objects.create(genreType='Drama')
genre2 = Genre.objects.create(genreType='Crime')
genre3 = Genre.objects.create(genreType='Action')
genre4 = Genre.objects.create(genreType='Comedy')
genre5 = Genre.objects.create(genreType='Thriller')
genre6 = Genre.objects.create(genreType='Fantasy')
genre7 = Genre.objects.create(genreType='Science Fiction')
genre8 = Genre.objects.create(genreType='Horror')
genre9 = Genre.objects.create(genreType='Adventure')
genre10 = Genre.objects.create(genreType='Romance')

# ==========================
# ACTORS (Batch 1)
# ==========================
actor1 = Actor.objects.create(actorName='Tim Robbins')
actor2 = Actor.objects.create(actorName='Morgan Freeman')
actor3 = Actor.objects.create(actorName='Marlon Brando')
actor4 = Actor.objects.create(actorName='Al Pacino')
actor5 = Actor.objects.create(actorName='Christian Bale')
actor6 = Actor.objects.create(actorName='Heath Ledger')
actor7 = Actor.objects.create(actorName='John Travolta')
actor8 = Actor.objects.create(actorName='Samuel L. Jackson')
actor9 = Actor.objects.create(actorName='Tom Hanks')
actor10 = Actor.objects.create(actorName='Robin Wright')
actor11 = Actor.objects.create(actorName='Bryan Cranston')
actor12 = Actor.objects.create(actorName='Aaron Paul')
actor13 = Actor.objects.create(actorName='Peter Dinklage')
actor14 = Actor.objects.create(actorName='Emilia Clarke')
actor15 = Actor.objects.create(actorName='Steve Carell')
actor16 = Actor.objects.create(actorName='John Krasinski')
actor17 = Actor.objects.create(actorName='Jennifer Aniston')
actor18 = Actor.objects.create(actorName='Courteney Cox')
actor19 = Actor.objects.create(actorName='Millie Bobby Brown')
actor20 = Actor.objects.create(actorName='Finn Wolfhard')

# ==========================
# ACTORS (Batch 2)
# ==========================
actor21 = Actor.objects.create(actorName='Emma Watson')
actor22 = Actor.objects.create(actorName='Dan Stevens')
actor23 = Actor.objects.create(actorName='Millie Bobby Brown')  # Note: Duplicate, you may want to use actor19 instead
actor24 = Actor.objects.create(actorName='Henry Cavill')
actor25 = Actor.objects.create(actorName='Angelina Jolie')
actor26 = Actor.objects.create(actorName='Elle Fanning')
actor27 = Actor.objects.create(actorName='Anya Taylor-Joy')
actor28 = Actor.objects.create(actorName='Maisie Williams')
actor29 = Actor.objects.create(actorName='Ryan Reynolds')
actor30 = Actor.objects.create(actorName='Gal Gadot')
actor31 = Actor.objects.create(actorName="Lupita Nyong'o")
actor32 = Actor.objects.create(actorName='Winston Duke')
actor33 = Actor.objects.create(actorName='Penn Badgley')
actor34 = Actor.objects.create(actorName='Victoria Pedretti')
actor35 = Actor.objects.create(actorName='Nina Dobrev')
actor36 = Actor.objects.create(actorName='Paul Wesley')
actor37 = Actor.objects.create(actorName='Gabriel Macht')
actor38 = Actor.objects.create(actorName='Patrick J. Adams')
actor39 = Actor.objects.create(actorName='Eliza Taylor')
actor40 = Actor.objects.create(actorName='Bob Morley')
actor41 = Actor.objects.create(actorName='Karl Urban')
actor42 = Actor.objects.create(actorName='Jack Quaid')
actor43 = Actor.objects.create(actorName='Cillian Murphy')
actor44 = Actor.objects.create(actorName='Paul Anderson')
actor45 = Actor.objects.create(actorName='John Cena')
actor46 = Actor.objects.create(actorName='Danielle Brooks')
actor47 = Actor.objects.create(actorName='Jaz Sinclair')
actor48 = Actor.objects.create(actorName='Chance Perdomo')
actor49 = Actor.objects.create(actorName='Paul Giamatti')
actor50 = Actor.objects.create(actorName='Damian Lewis')

# ==========================
# SHOWS (Batch 1)
# ==========================
show1 = Show.objects.create(
    showTitle='The Shawshank Redemption',
    showDescription='Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.',
    showType='Movie',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/The_Shawshank_Redemption.jpg',
    releaseDate=date(1994, 9, 23)
)
show1.genres.add(genre1)
show1.actors.add(actor1, actor2)

show2 = Show.objects.create(
    showTitle='The Godfather',
    showDescription='The aging patriarch of an organized crime dynasty transfers control of his clandestine empire to his reluctant son.',
    showType='Movie',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/The_GodFather.jpg',
    releaseDate=date(1972, 3, 24)
)
show2.genres.add(genre1, genre2)
show2.actors.add(actor3, actor4)

show3 = Show.objects.create(
    showTitle='The Dark Knight',
    showDescription='When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological and physical tests of his ability to fight injustice.',
    showType='Movie',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/The_Dark_Knight.jpg',
    releaseDate=date(2008, 7, 18)
)
show3.genres.add(genre3, genre2, genre1)
show3.actors.add(actor5, actor6)

show4 = Show.objects.create(
    showTitle='Pulp Fiction',
    showDescription='The lives of two mob hitmen, a boxer, a gangster and his wife intertwine in four tales of violence and redemption.',
    showType='Movie',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/Pulp_Fiction.jpg',
    releaseDate=date(1994, 10, 14)
)
show4.genres.add(genre2, genre1)
show4.actors.add(actor7, actor8)

show5 = Show.objects.create(
    showTitle='Forrest Gump',
    showDescription='The presidencies of Kennedy and Johnson, the Vietnam War, the Watergate scandal and other historical events unfold from the perspective of an Alabama man with an IQ of 75.',
    showType='Movie',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/Forrest_Gump.jpg',
    releaseDate=date(1994, 7, 6)
)
show5.genres.add(genre1, genre10)
show5.actors.add(actor9, actor10)

show6 = Show.objects.create(
    showTitle='Breaking Bad',
    showDescription='A high school chemistry teacher diagnosed with inoperable lung cancer turns to manufacturing and selling methamphetamine in order to secure his familys future.',
    showType='TvShow',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/Breaking_Bad.jpg',
    releaseDate=date(2008, 1, 20)
)
show6.genres.add(genre2, genre1, genre5)
show6.actors.add(actor11, actor12)

show7 = Show.objects.create(
    showTitle='Game of Thrones',
    showDescription='Nine noble families fight for control over the lands of Westeros, while an ancient enemy returns after being dormant for millennia.',
    showType='TvShow',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/Game_of_Thrones.jpg',
    releaseDate=date(2011, 4, 17)
)
show7.genres.add(genre9, genre1, genre6)
show7.actors.add(actor13, actor14)

show8 = Show.objects.create(
    showTitle='The Office',
    showDescription='A mockumentary on a group of typical office workers, where the workday consists of ego clashes, inappropriate behavior, and tedium.',
    showType='TvShow',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/The_Office.jpg',
    releaseDate=date(2005, 3, 24)
)
show8.genres.add(genre4)
show8.actors.add(actor15, actor16)

show9 = Show.objects.create(
    showTitle='Friends',
    showDescription='Follows the personal and professional lives of six twenty to thirty-something-year-old friends living in Manhattan.',
    showType='TvShow',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/Friends.jpg',
    releaseDate=date(1994, 9, 22)
)
show9.genres.add(genre4, genre10)
show9.actors.add(actor17, actor18)

show10 = Show.objects.create(
    showTitle='Stranger Things',
    showDescription='When a young boy disappears, his mother, a police chief and his friends must confront terrifying supernatural forces in order to get him back.',
    showType='TvShow',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/Strangers_Things.jpg',
    releaseDate=date(2016, 7, 15)
)
show10.genres.add(genre1, genre6, genre8, genre7)
show10.actors.add(actor19, actor20)

# ==========================
# SHOWS (Batch 2)
# ==========================
show11 = Show.objects.create(
    showTitle='Beauty and the Beast',
    showDescription='A selfish prince is cursed to become a monster for the rest of his life, unless he learns to fall in love with a beautiful young woman he keeps prisoner.',
    showType='Movie',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/Beauty_and_the_beast.jpg',
    releaseDate=date(2017, 3, 17)
)
show11.genres.add(genre6, genre10)
show11.actors.add(actor21, actor22)

show12 = Show.objects.create(
    showTitle='Enola Holmes',
    showDescription="When Enola Holmes, Sherlock's teen sister, discovers her mother missing, she sets off to find her, becoming a super-sleuth in her own right.",
    showType='Movie',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/Enola_holmes.jpg',
    releaseDate=date(2020, 9, 23)
)
show12.genres.add(genre9, genre2, genre1)
show12.actors.add(actor19, actor24)  # Note: Using actor19 (Millie Bobby Brown from batch 1)

show13 = Show.objects.create(
    showTitle='Maleficent',
    showDescription='A vengeful fairy is driven to curse an infant princess, only to discover that the child may be the one person who can restore peace to their troubled land.',
    showType='Movie',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/Maleficent.jpg',
    releaseDate=date(2014, 5, 30)
)
show13.genres.add(genre9, genre6)
show13.actors.add(actor25, actor26)

show14 = Show.objects.create(
    showTitle='The New Mutants',
    showDescription='Five young mutants, just discovering their abilities while held in a secret facility against their will, fight to escape their past sins and save themselves.',
    showType='Movie',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/The_New_Mutants.jpg',
    releaseDate=date(2020, 8, 28)
)
show14.genres.add(genre3, genre8, genre7)
show14.actors.add(actor27, actor28)

show15 = Show.objects.create(
    showTitle='Red Notice',
    showDescription="An FBI profiler pursuing the world's most wanted art thief becomes his reluctant partner in crime to catch an elusive crook who's always one step ahead.",
    showType='Movie',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/Red_Notice.jpg',
    releaseDate=date(2021, 11, 12)
)
show15.genres.add(genre3, genre4, genre2)
show15.actors.add(actor29, actor30)

show16 = Show.objects.create(
    showTitle='Us',
    showDescription='A family\'s serene beach vacation turns to chaos when their doppelgängers appear and begin to terrorize them.',
    showType='Movie',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/Us.jpg',
    releaseDate=date(2019, 3, 22)
)
show16.genres.add(genre8, genre5)
show16.actors.add(actor31, actor32)

show17 = Show.objects.create(
    showTitle='You',
    showDescription='A dangerously charming, intensely obsessive young man goes to extreme measures to insert himself into the lives of those he is transfixed by.',
    showType='TvShow',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/You.jpg',
    releaseDate=date(2018, 9, 9)
)
show17.genres.add(genre2, genre1, genre10, genre5)
show17.actors.add(actor33, actor34)

show18 = Show.objects.create(
    showTitle='The Vampire Diaries',
    showDescription='The lives, loves, dangers and disasters in the town, Mystic Falls, Virginia. Creatures of unspeakable horror lurk beneath this town as a teenage girl is suddenly torn between two vampire brothers.',
    showType='TvShow',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/The_Vampire_Diaries.jpg',
    releaseDate=date(2009, 9, 10)
)
show18.genres.add(genre1, genre6, genre8, genre10)
show18.actors.add(actor35, actor36)

show19 = Show.objects.create(
    showTitle='Suits',
    showDescription='On the run from a drug deal gone bad, brilliant college dropout Mike Ross finds himself working with Harvey Specter, one of New York City\'s best lawyers.',
    showType='TvShow',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/Suits.jpg',
    releaseDate=date(2011, 6, 23)
)
show19.genres.add(genre4, genre1)
show19.actors.add(actor37, actor38)

show20 = Show.objects.create(
    showTitle='The 100',
    showDescription='Set 97 years after a nuclear war destroyed civilization, when a spaceship housing humanity\'s lone survivors sends 100 juvenile delinquents back to Earth.',
    showType='TvShow',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/The_100.jpg',
    releaseDate=date(2014, 3, 19)
)
show20.genres.add(genre1, genre7)
show20.actors.add(actor39, actor40)

show21 = Show.objects.create(
    showTitle='The Boys',
    showDescription='A group of vigilantes set out to take down corrupt superheroes who abuse their superpowers.',
    showType='TvShow',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/The_Boys.jpg',
    releaseDate=date(2019, 7, 26)
)
show21.genres.add(genre3, genre4, genre2, genre7)
show21.actors.add(actor41, actor42)

show22 = Show.objects.create(
    showTitle='Peaky Blinders',
    showDescription='A gangster family epic set in 1900s England, centering on a gang who sew razor blades in the peaks of their caps, and their fierce boss Tommy Shelby.',
    showType='TvShow',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/Peaky_Blinders.jpg',
    releaseDate=date(2013, 9, 12)
)
show22.genres.add(genre2, genre1)
show22.actors.add(actor43, actor44)

show23 = Show.objects.create(
    showTitle='Peacemaker',
    showDescription='The continuing story of Peacemaker – a compellingly vainglorious man who believes in peace at any cost, no matter how many people he has to kill to get it.',
    showType='TvShow',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/Peacemaker.jpg',
    releaseDate=date(2022, 1, 13)
)
show23.genres.add(genre3, genre9, genre4, genre7)
show23.actors.add(actor45, actor46)

show24 = Show.objects.create(
    showTitle='Gen V',
    showDescription='From the world of The Boys comes Gen V, which explores the first generation of superheroes to know that their super powers are from Compound V.',
    showType='TvShow',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/GenV.jpg',
    releaseDate=date(2023, 9, 29)
)
show24.genres.add(genre3, genre1, genre7)
show24.actors.add(actor47, actor48)

show25 = Show.objects.create(
    showTitle='Billions',
    showDescription='U.S. Attorney Chuck Rhoades goes after hedge fund king Bobby Axelrod in a battle between two powerful New York figures.',
    showType='TvShow',
    imageUrl='https://raw.githubusercontent.com/lwazi7373/MoonsHub/main/images/Billions.jpg',
    releaseDate=date(2016, 1, 17)
)
show25.genres.add(genre1)
show25.actors.add(actor49, actor50)

# ==========================
# SEASONS (Batch 1)
# ==========================
# Breaking Bad seasons
season1 = Season.objects.create(show=show6, seasonNumber=1, seasonTitle='Season 1')
season2 = Season.objects.create(show=show6, seasonNumber=2, seasonTitle='Season 2')
season3 = Season.objects.create(show=show6, seasonNumber=3, seasonTitle='Season 3')
season4 = Season.objects.create(show=show6, seasonNumber=4, seasonTitle='Season 4')
season5 = Season.objects.create(show=show6, seasonNumber=5, seasonTitle='Season 5')

# Game of Thrones seasons
season6 = Season.objects.create(show=show7, seasonNumber=1, seasonTitle='Season 1')
season7 = Season.objects.create(show=show7, seasonNumber=2, seasonTitle='Season 2')
season8 = Season.objects.create(show=show7, seasonNumber=3, seasonTitle='Season 3')
season9 = Season.objects.create(show=show7, seasonNumber=4, seasonTitle='Season 4')
season10 = Season.objects.create(show=show7, seasonNumber=5, seasonTitle='Season 5')
season11 = Season.objects.create(show=show7, seasonNumber=6, seasonTitle='Season 6')
season12 = Season.objects.create(show=show7, seasonNumber=7, seasonTitle='Season 7')
season13 = Season.objects.create(show=show7, seasonNumber=8, seasonTitle='Season 8')

# The Office seasons
season14 = Season.objects.create(show=show8, seasonNumber=1, seasonTitle='Season 1')
season15 = Season.objects.create(show=show8, seasonNumber=2, seasonTitle='Season 2')
season16 = Season.objects.create(show=show8, seasonNumber=3, seasonTitle='Season 3')
season17 = Season.objects.create(show=show8, seasonNumber=4, seasonTitle='Season 4')
season18 = Season.objects.create(show=show8, seasonNumber=5, seasonTitle='Season 5')
season19 = Season.objects.create(show=show8, seasonNumber=6, seasonTitle='Season 6')
season20 = Season.objects.create(show=show8, seasonNumber=7, seasonTitle='Season 7')
season21 = Season.objects.create(show=show8, seasonNumber=8, seasonTitle='Season 8')
season22 = Season.objects.create(show=show8, seasonNumber=9, seasonTitle='Season 9')

# Friends seasons
season23 = Season.objects.create(show=show9, seasonNumber=1, seasonTitle='Season 1')
season24 = Season.objects.create(show=show9, seasonNumber=2, seasonTitle='Season 2')
season25 = Season.objects.create(show=show9, seasonNumber=3, seasonTitle='Season 3')
season26 = Season.objects.create(show=show9, seasonNumber=4, seasonTitle='Season 4')
season27 = Season.objects.create(show=show9, seasonNumber=5, seasonTitle='Season 5')
season28 = Season.objects.create(show=show9, seasonNumber=6, seasonTitle='Season 6')
season29 = Season.objects.create(show=show9, seasonNumber=7, seasonTitle='Season 7')
season30 = Season.objects.create(show=show9, seasonNumber=8, seasonTitle='Season 8')
season31 = Season.objects.create(show=show9, seasonNumber=9, seasonTitle='Season 9')
season32 = Season.objects.create(show=show9, seasonNumber=10, seasonTitle='Season 10')

# Stranger Things seasons
season33 = Season.objects.create(show=show10, seasonNumber=1, seasonTitle='Season 1')
season34 = Season.objects.create(show=show10, seasonNumber=2, seasonTitle='Season 2')
season35 = Season.objects.create(show=show10, seasonNumber=3, seasonTitle='Season 3')
season36 = Season.objects.create(show=show10, seasonNumber=4, seasonTitle='Season 4')

# ==========================
# SEASONS (Batch 2)
# ==========================
# You seasons
season37 = Season.objects.create(show=show17, seasonNumber=1, seasonTitle='Season 1')
season38 = Season.objects.create(show=show17, seasonNumber=2, seasonTitle='Season 2')
season39 = Season.objects.create(show=show17, seasonNumber=3, seasonTitle='Season 3')
season40 = Season.objects.create(show=show17, seasonNumber=4, seasonTitle='Season 4')

# The Vampire Diaries seasons
season41 = Season.objects.create(show=show18, seasonNumber=1, seasonTitle='Season 1')
season42 = Season.objects.create(show=show18, seasonNumber=2, seasonTitle='Season 2')
season43 = Season.objects.create(show=show18, seasonNumber=3, seasonTitle='Season 3')
season44 = Season.objects.create(show=show18, seasonNumber=4, seasonTitle='Season 4')
season45 = Season.objects.create(show=show18, seasonNumber=5, seasonTitle='Season 5')
season46 = Season.objects.create(show=show18, seasonNumber=6, seasonTitle='Season 6')
season47 = Season.objects.create(show=show18, seasonNumber=7, seasonTitle='Season 7')
season48 = Season.objects.create(show=show18, seasonNumber=8, seasonTitle='Season 8')

# Suits seasons
season49 = Season.objects.create(show=show19, seasonNumber=1, seasonTitle='Season 1')
season50 = Season.objects.create(show=show19, seasonNumber=2, seasonTitle='Season 2')
season51 = Season.objects.create(show=show19, seasonNumber=3, seasonTitle='Season 3')
season52 = Season.objects.create(show=show19, seasonNumber=4, seasonTitle='Season 4')
season53 = Season.objects.create(show=show19, seasonNumber=5, seasonTitle='Season 5')
season54 = Season.objects.create(show=show19, seasonNumber=6, seasonTitle='Season 6')
season55 = Season.objects.create(show=show19, seasonNumber=7, seasonTitle='Season 7')
season56 = Season.objects.create(show=show19, seasonNumber=8, seasonTitle='Season 8')
season57 = Season.objects.create(show=show19, seasonNumber=9, seasonTitle='Season 9')

# The 100 seasons
season58 = Season.objects.create(show=show20, seasonNumber=1, seasonTitle='Season 1')
season59 = Season.objects.create(show=show20, seasonNumber=2, seasonTitle='Season 2')
season60 = Season.objects.create(show=show20, seasonNumber=3, seasonTitle='Season 3')
season61 = Season.objects.create(show=show20, seasonNumber=4, seasonTitle='Season 4')
season62 = Season.objects.create(show=show20, seasonNumber=5, seasonTitle='Season 5')
season63 = Season.objects.create(show=show20, seasonNumber=6, seasonTitle='Season 6')
season64 = Season.objects.create(show=show20, seasonNumber=7, seasonTitle='Season 7')

# The Boys seasons
season65 = Season.objects.create(show=show21, seasonNumber=1, seasonTitle='Season 1')
season66 = Season.objects.create(show=show21, seasonNumber=2, seasonTitle='Season 2')
season67 = Season.objects.create(show=show21, seasonNumber=3, seasonTitle='Season 3')
season68 = Season.objects.create(show=show21, seasonNumber=4, seasonTitle='Season 4')

# Peaky Blinders seasons
season69 = Season.objects.create(show=show22, seasonNumber=1, seasonTitle='Season 1')
season70 = Season.objects.create(show=show22, seasonNumber=2, seasonTitle='Season 2')
season71 = Season.objects.create(show=show22, seasonNumber=3, seasonTitle='Season 3')
season72 = Season.objects.create(show=show22, seasonNumber=4, seasonTitle='Season 4')
season73 = Season.objects.create(show=show22, seasonNumber=5, seasonTitle='Season 5')
season74 = Season.objects.create(show=show22, seasonNumber=6, seasonTitle='Season 6')

# Peacemaker season
season75 = Season.objects.create(show=show23, seasonNumber=1, seasonTitle='Season 1')

# Gen V season
season76 = Season.objects.create(show=show24, seasonNumber=1, seasonTitle='Season 1')

# Billions seasons
season77 = Season.objects.create(show=show25, seasonNumber=1, seasonTitle='Season 1')
season78 = Season.objects.create(show=show25, seasonNumber=2, seasonTitle='Season 2')
season79 = Season.objects.create(show=show25, seasonNumber=3, seasonTitle='Season 3')
season80 = Season.objects.create(show=show25, seasonNumber=4, seasonTitle='Season 4')
season81 = Season.objects.create(show=show25, seasonNumber=5, seasonTitle='Season 5')
season82 = Season.objects.create(show=show25, seasonNumber=6, seasonTitle='Season 6')
season83 = Season.objects.create(show=show25, seasonNumber=7, seasonTitle='Season 7')

# ==========================
# EPISODES (Batch 1)
# ==========================
# Breaking Bad episodes
Episode.objects.create(season=season1, episodeNumber=1, episodeTitle='Pilot', episodeDescription='Walter White, a struggling high school chemistry teacher, is diagnosed with lung cancer and turns to cooking methamphetamine.')
Episode.objects.create(season=season1, episodeNumber=2, episodeTitle="Cat's in the Bag...", episodeDescription='Walt and Jesse attempt to tie up loose ends. The desperate situation gets more complicated with the flip of a coin.')
Episode.objects.create(season=season1, episodeNumber=3, episodeTitle="...And the Bag's in the River", episodeDescription='Walter deals with the remains of Emilio while Jesse deals with the remains of Krazy-8.')

# Game of Thrones episodes
Episode.objects.create(season=season6, episodeNumber=1, episodeTitle='Winter Is Coming', episodeDescription="Jon Arryn, the Hand of the King, is dead. King Robert Baratheon plans to ask his oldest friend, Eddard Stark, to take Jon's place.")
Episode.objects.create(season=season6, episodeNumber=2, episodeTitle='The Kingsroad', episodeDescription="While Bran recovers from his fall, Ned takes only his daughters to King's Landing. Jon Snow goes with his uncle Benjen to the Wall.")
Episode.objects.create(season=season6, episodeNumber=3, episodeTitle='Lord Snow', episodeDescription="Jon begins his training with the Night's Watch; Ned confronts his past and future at King's Landing.")

# The Office episodes
Episode.objects.create(season=season14, episodeNumber=1, episodeTitle='Pilot', episodeDescription='A documentary crew arrives at the Scranton branch of the Dunder Mifflin Paper Company to observe the employees.')
Episode.objects.create(season=season14, episodeNumber=2, episodeTitle='Diversity Day', episodeDescription="Michael's off-color remark puts a sensitivity trainer in the office for a presentation, which prompts Michael to create his own.")

# Friends episodes
Episode.objects.create(season=season23, episodeNumber=1, episodeTitle='The Pilot', episodeDescription='Rachel Green flees her wedding and seeks out childhood friend Monica Geller, a New York City chef.')
Episode.objects.create(season=season23, episodeNumber=2, episodeTitle='The One with the Sonogram at the End', episodeDescription="Ross' lesbian ex-wife is pregnant with his child, and he doesn't like her choice of last names for the baby.")

# Stranger Things episodes
Episode.objects.create(season=season33, episodeNumber=1, episodeTitle='Chapter One: The Vanishing of Will Byers', episodeDescription="On his way home from a friend's house, young Will sees something terrifying. Nearby, a sinister secret lurks in the depths of a government lab.")
Episode.objects.create(season=season33, episodeNumber=2, episodeTitle='Chapter Two: The Weirdo on Maple Street', episodeDescription='Lucas, Mike and Dustin try to talk to the girl they found in the woods. Hopper questions an anxious Joyce about an unsettling phone call.')

# ==========================
# EPISODES (Batch 2)
# ==========================
# You episodes
Episode.objects.create(season=season37, episodeNumber=1, episodeTitle='Pilot', episodeDescription='Beck, an aspiring writer, catches the attention of Joe, a bookstore manager, who becomes instantly infatuated with her.')
Episode.objects.create(season=season37, episodeNumber=2, episodeTitle='The Last Nice Guy in New York', episodeDescription="Joe's obsession with Beck takes a dangerous turn as he uses social media and technology to track her every move.")

# The Vampire Diaries episodes
Episode.objects.create(season=season41, episodeNumber=1, episodeTitle='Pilot', episodeDescription='Elena Gilbert is drawn to mysterious new student Stefan Salvatore. But Stefan is hiding a deadly secret.')
Episode.objects.create(season=season41, episodeNumber=2, episodeTitle='The Night of the Comet', episodeDescription='As Mystic Falls gets ready for a festival, Stefan and Damon try to sort out their differences.')

# Suits episodes
Episode.objects.create(season=season49, episodeNumber=1, episodeTitle='Pilot', episodeDescription="College dropout Mike Ross accidentally lands a job with Harvey Specter, one of New York's best lawyers.")
Episode.objects.create(season=season49, episodeNumber=2, episodeTitle='Errors and Omissions', episodeDescription="Harvey tests Mike's skills when he has him negotiate a takeover. Jessica orders Harvey to fire Mike.")

# The 100 episodes
Episode.objects.create(season=season58, episodeNumber=1, episodeTitle='Pilot', episodeDescription='Ninety-seven years after nuclear Armageddon destroyed Earth, 100 juvenile delinquents are sent back to the planet.')
Episode.objects.create(season=season58, episodeNumber=2, episodeTitle='Earth Skills', episodeDescription='Discovering that Jasper may still be alive, Clarke, Bellamy, Octavia, Finn, and Monty set out to find him.')

# The Boys episodes
Episode.objects.create(season=season65, episodeNumber=1, episodeTitle='The Name of the Game', episodeDescription="Hughie Campbell's life is shattered when his girlfriend is killed by a superhero, leading him to team up with Billy Butcher.")
Episode.objects.create(season=season65, episodeNumber=2, episodeTitle='Cherry', episodeDescription="The Boys target Translucent, and Hughie inserts himself into Annie's life to get intel on The Seven.")

# Peaky Blinders episodes
Episode.objects.create(season=season69, episodeNumber=1, episodeTitle='Episode 1', episodeDescription='Thomas Shelby and his brothers return to Birmingham after serving in World War I and plan to move up in the world.')
Episode.objects.create(season=season69, episodeNumber=2, episodeTitle='Episode 2', episodeDescription='Thomas provokes a local kingpin by fixing a horse race and starts a war with a gypsy family.')

# Peacemaker episodes
Episode.objects.create(season=season75, episodeNumber=1, episodeTitle='A Whole New Whirled', episodeDescription='After recovering from his injuries, Peacemaker returns to his trailer home to find a new assignment waiting.')
Episode.objects.create(season=season75, episodeNumber=2, episodeTitle='Best Friends, For Never', episodeDescription="After Peacemaker's hazardous escape, tension and mistrust build within the team.")

# Gen V episodes
Episode.objects.create(season=season76, episodeNumber=1, episodeTitle='God U.', episodeDescription="Students with superpowers attend Godolkin University, the country's only college exclusively for superheroes.")
Episode.objects.create(season=season76, episodeNumber=2, episodeTitle='First Day', episodeDescription='Marie navigates her first day at God U while trying to understand her dangerous blood-manipulation powers.')

# Billions episodes
Episode.objects.create(season=season77, episodeNumber=1, episodeTitle='Pilot', episodeDescription='U.S. Attorney Chuck Rhoades targets hedge fund king Bobby Axelrod in a high-stakes game of cat and mouse.')
Episode.objects.create(season=season77, episodeNumber=2, episodeTitle='Naming Rights', episodeDescription="Chuck's investigation intensifies, while Axe makes a bold move involving a children's hospital naming rights.")

# ==========================
# FAVORITES
# ==========================
# Note: The SQL uses userId 2 and 3, but we only created users 1 and 2
# Adjusting to use user1 and user2 instead
Favorite.objects.create(user=user2, show=show1)
Favorite.objects.create(user=user2, show=show3)
Favorite.objects.create(user=user2, show=show6)
Favorite.objects.create(user=user2, show=show10)
Favorite.objects.create(user=user1, show=show2)
Favorite.objects.create(user=user1, show=show5)
Favorite.objects.create(user=user1, show=show7)
Favorite.objects.create(user=user1, show=show9)

# ==========================
# RATINGS (Batch 1)
# ==========================
# Note: The SQL inserts ratings without userId, but the Django model requires a user
# Creating ratings for user1 as default
Rating.objects.create(user=user1, show=show1, rating=9)
Rating.objects.create(user=user1, show=show2, rating=9)
Rating.objects.create(user=user1, show=show3, rating=9)
Rating.objects.create(user=user1, show=show4, rating=9)
Rating.objects.create(user=user1, show=show5, rating=9)
Rating.objects.create(user=user1, show=show6, rating=10)
Rating.objects.create(user=user1, show=show7, rating=9)
Rating.objects.create(user=user1, show=show8, rating=9)
Rating.objects.create(user=user1, show=show9, rating=9)
Rating.objects.create(user=user1, show=show10, rating=9)

# ==========================
# RATINGS (Batch 2)
# ==========================
Rating.objects.create(user=user1, show=show11, rating=7)
Rating.objects.create(user=user1, show=show12, rating=7)
Rating.objects.create(user=user1, show=show13, rating=7)
Rating.objects.create(user=user1, show=show14, rating=5)
Rating.objects.create(user=user1, show=show15, rating=6)
Rating.objects.create(user=user1, show=show16, rating=7)
Rating.objects.create(user=user1, show=show17, rating=8)
Rating.objects.create(user=user1, show=show18, rating=8)
Rating.objects.create(user=user1, show=show19, rating=9)
Rating.objects.create(user=user1, show=show20, rating=8)
Rating.objects.create(user=user1, show=show21, rating=9)
Rating.objects.create(user=user1, show=show22, rating=9)
Rating.objects.create(user=user1, show=show23, rating=8)
Rating.objects.create(user=user1, show=show24, rating=8)
Rating.objects.create(user=user1, show=show25, rating=8)

print("Database seeding completed successfully!")
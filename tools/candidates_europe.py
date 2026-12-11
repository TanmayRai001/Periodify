"""Candidates for France, Spain, Germany and Russia, decade by decade, in the spelling the local store uses.
These are candidates only: resolve-songs.py keeps a song when Apple's catalogue has it and dates it inside the decade."""

EUROPE = {
    'France': {
        1900: [('Félix Mayol', 'Viens poupoule'), ('Félix Mayol', 'La Paimpolaise'), ('Polin', 'La petite Tonkinoise'), ('Aristide Bruant', "Nini peau d'chien"), ('Yvette Guilbert', 'Madame Arthur'), ('Dranem', 'Les petits pois')],
        1910: [('Harry Fragson', 'Reviens'), ('Félix Mayol', 'Les mains de femmes'), ('Bach', 'Quand Madelon'), ('Montéhus', 'La butte rouge'), ('Mistinguett', 'La java')],
        1920: [('Mistinguett', 'Mon homme'), ('Maurice Chevalier', 'Valentine'), ('Damia', 'Les goélands'), ('Fréhel', "J'ai l'cafard"), ('Mistinguett', 'Ça c\'est Paris'), ('Joséphine Baker', 'La petite Tonkinoise'), ('Georges Milton', "J'ai ma combine")],
        1930: [('Joséphine Baker', "J'ai deux amours"), ('Charles Trenet', 'Je chante'), ('Charles Trenet', "Y'a d'la joie"), ('Charles Trenet', 'Boum'), ('Lucienne Boyer', "Parlez-moi d'amour"), ('Tino Rossi', 'Marinella'), ('Jean Sablon', 'Vous qui passez sans me voir'), ('Rina Ketty', "J'attendrai"), ('Django Reinhardt', 'Minor Swing')],
        1940: [('Édith Piaf', 'La vie en rose'), ('Charles Trenet', 'La mer'), ('Charles Trenet', 'Douce France'), ('Yves Montand', 'Les feuilles mortes'), ('Django Reinhardt', 'Nuages'), ('Lucienne Delyle', 'Mon amant de Saint-Jean'), ('Léo Marjane', 'Seule ce soir'), ('Édith Piaf', 'Les trois cloches')],
        1950: [('Édith Piaf', "L'hymne à l'amour"), ('Édith Piaf', 'Milord'), ('Georges Brassens', 'La mauvaise réputation'), ('Dalida', 'Bambino'), ('Charles Aznavour', 'Sur ma vie'), ('Jacques Brel', "Quand on n'a que l'amour"), ('Jacques Brel', 'Ne me quitte pas'), ('Yves Montand', 'À Paris')],
        1960: [('Charles Aznavour', 'La bohème'), ('Françoise Hardy', 'Tous les garçons et les filles'), ('Johnny Hallyday', "Que je t'aime"), ('France Gall', 'Poupée de cire, poupée de son'), ('Claude François', "Comme d'habitude"), ('Joe Dassin', 'Siffler sur la colline'), ('Sylvie Vartan', 'La plus belle pour aller danser'), ('Serge Gainsbourg', "Je t'aime... moi non plus")],
        1970: [('Joe Dassin', "L'été indien"), ('Michel Sardou', "La maladie d'amour"), ('Michel Polnareff', 'Lettre à France'), ('Dalida', 'Paroles, paroles'), ('Cerrone', 'Supernature'), ('Alain Souchon', 'Allô maman bobo'), ('Véronique Sanson', 'Amoureuse'), ('Joe Dassin', 'Les Champs-Élysées')],
        1980: [('France Gall', "Ella, elle l'a"), ('Desireless', 'Voyage, voyage'), ('Indochine', "L'aventurier"), ('Mylène Farmer', 'Libertine'), ('Téléphone', 'Cendrillon'), ('Daniel Balavoine', "L'Aziza"), ('Jean-Jacques Goldman', 'Je te donne'), ('Étienne Daho', 'Week-end à Rome')],
        1990: [('MC Solaar', 'Bouge de là'), ('Mylène Farmer', 'Désenchantée'), ('Daft Punk', 'Around the World'), ('Air', 'Sexy Boy'), ('IAM', 'Petit frère'), ('Alain Bashung', 'Osez Joséphine'), ('Manu Chao', 'Clandestino'), ('Francis Cabrel', "Je l'aime à mourir"), ('Pascal Obispo', "Lucie")],
        2000: [('Alizée', 'Moi... Lolita'), ('Phoenix', 'If I Ever Feel Better'), ('Justice', 'D.A.N.C.E.'), ('Carla Bruni', "Quelqu'un m'a dit"), ("Diam's", 'La boulette'), ('Christophe Maé', "On s'attache"), ('Camille', 'Ta douleur'), ('Daft Punk', 'One More Time')],
        2010: [('Zaz', 'Je veux'), ('Indila', 'Dernière danse'), ('GIMS', 'Bella'), ('Jain', 'Makeba'), ('Kendji Girac', 'Andalouse'), ('Aya Nakamura', 'Djadja'), ('Christine and the Queens', 'Christine'), ('Louane', 'Avenir')],
        2020: [('Clara Luciani', 'Respire encore'), ('Juliette Armanet', 'Le dernier jour du disco'), ('Zaho de Sagazan', 'La symphonie des éclairs'), ('Jul', 'Bande organisée'), ('Barbara Pravi', 'Voilà'), ('Aya Nakamura', 'Jolie nana'), ('Pomme', 'grandiose'), ('Gazo', 'DIE')],
    },
    'Spain': {
        1900: [('Antonio Chacón', 'Malagueña'), ('La Niña de los Peines', 'Tangos'), ('Manuel Torre', 'Siguiriyas')],
        1910: [('La Niña de los Peines', 'Peteneras'), ('Raquel Meller', 'El relicario'), ('Antonio Chacón', 'Granaína'), ('Manuel Torre', 'Fandangos')],
        1920: [('Raquel Meller', 'La violetera'), ('Raquel Meller', 'El relicario'), ('Miguel Fleta', 'Ay, ay, ay'), ('La Niña de los Peines', 'Bulerías'), ('Antonio Chacón', 'Caracoles'), ('Manuel Vallejo', 'Fandangos')],
        1930: [('Imperio Argentina', 'Los piconeros'), ('Imperio Argentina', 'Antonio Vargas Heredia'), ('Angelillo', 'La hija de Juan Simón'), ('Estrellita Castro', 'Mi jaca'), ('Estrellita Castro', 'Suspiros de España'), ('Miguel de Molina', 'Ojos verdes')],
        1940: [('Concha Piquer', 'Tatuaje'), ('Concha Piquer', 'Ojos verdes'), ('Antonio Machín', 'Angelitos negros'), ('Jorge Sepúlveda', 'Mirando al mar'), ('Juanito Valderrama', 'El emigrante'), ('Lola Flores', 'La zarzamora'), ('Antonio Machín', 'Dos gardenias')],
        1950: [('Sara Montiel', 'Fumando espero'), ('Joselito', 'La campanera'), ('Antonio Molina', 'Soy minero'), ('Lola Flores', 'Pena, penita, pena'), ('Juanito Valderrama', 'El emigrante'), ('Sara Montiel', 'La violetera'), ('Luis Mariano', 'Violetas imperiales')],
        1960: [('Los Bravos', 'Black Is Black'), ('Raphael', 'Yo soy aquél'), ('Massiel', 'La, la, la'), ('Dúo Dinámico', 'Quince años tiene mi amor'), ('Joan Manuel Serrat', 'Cantares'), ('Marisol', 'Tómbola'), ('Manolo Escobar', 'El porompompero'), ('Los Brincos', 'Flamenco')],
        1970: [('Julio Iglesias', 'Un canto a Galicia'), ('Mocedades', 'Eres tú'), ('Nino Bravo', 'Libre'), ('Camilo Sesto', 'Vivir así es morir de amor'), ('Las Grecas', 'Te estoy amando locamente'), ('Cecilia', 'Un ramito de violetas'), ('Baccara', 'Yes Sir, I Can Boogie'), ('Triana', 'Abre la puerta')],
        1980: [('Mecano', 'Hijo de la luna'), ('Alaska y Dinarama', 'A quién le importa'), ('Nacha Pop', 'Chica de ayer'), ('Radio Futura', 'Escuela de calor'), ('Hombres G', 'Devuélveme a mi chica'), ('El Último de la Fila', 'Insurrección'), ('Camarón de la Isla', 'La leyenda del tiempo'), ('Mecano', 'Me colé en una fiesta')],
        1990: [('Héroes del Silencio', 'Entre dos tierras'), ('Alejandro Sanz', 'Corazón partío'), ('Los del Río', 'Macarena'), ('La Oreja de Van Gogh', 'El 28'), ('Extremoduro', 'So payaso'), ('Rosana', 'El talismán'), ('Jarabe de Palo', 'La flaca'), ('Celtas Cortos', '20 de abril')],
        2000: [('David Bisbal', 'Ave María'), ('Amaral', 'Sin ti no soy nada'), ('Bebe', 'Malo'), ('La Oreja de Van Gogh', 'Rosas'), ('Melendi', 'Caminando por la vida'), ('Estopa', 'Vino tinto'), ('El Canto del Loco', 'Zapatillas'), ('Álex Ubago', 'Sin miedo a nada')],
        2010: [('Rosalía', 'MALAMENTE'), ('Pablo Alborán', 'Solamente tú'), ('C. Tangana', 'Mala mujer'), ('Enrique Iglesias', 'Bailando'), ('Aitana', 'Teléfono'), ('Leiva', 'La lluvia en los zapatos'), ('Vetusta Morla', 'Copenhague'), ('Izal', 'La mujer de verde')],
        2020: [('Rosalía', 'DESPECHÁ'), ('C. Tangana', 'Tú Me Dejaste De Querer'), ('Quevedo', 'Columbia'), ('Ana Mena', 'Música ligera'), ('Rigoberta Bandini', 'Ay mamá'), ('Chanel', 'SloMo'), ('Nebulossa', 'ZORRA'), ('Saiko', 'Supernova')],
    },
    'Germany': {
        1900: [('Otto Reutter', 'Der Überzieher'), ('Claire Waldoff', 'Hermann heeßt er'), ('Robert Steidl', 'Wir brauchen keine Schwiegermama')],
        1910: [('Claire Waldoff', 'Hermann heeßt er'), ('Otto Reutter', 'In fünfzig Jahren ist alles vorbei'), ('Claire Waldoff', 'Wer schmeißt denn da mit Lehm'), ('Otto Reutter', 'Ick wundre mir über jarnischt mehr')],
        1920: [('Richard Tauber', 'Dein ist mein ganzes Herz'), ('Marlene Dietrich', 'Ich bin von Kopf bis Fuß auf Liebe eingestellt'), ('Comedian Harmonists', 'Veronika, der Lenz ist da'), ('Claire Waldoff', 'Wer schmeißt denn da mit Lehm'), ('Otto Reutter', 'In fünfzig Jahren ist alles vorbei'), ('Bertolt Brecht', 'Die Moritat von Mackie Messer'), ('Richard Tauber', 'Gern hab ich die Frau\'n geküsst')],
        1930: [('Comedian Harmonists', 'Mein kleiner grüner Kaktus'), ('Comedian Harmonists', 'Veronika, der Lenz ist da'), ('Marlene Dietrich', 'Ich bin von Kopf bis Fuß auf Liebe eingestellt'), ('Zarah Leander', 'Der Wind hat mir ein Lied erzählt'), ('Zarah Leander', 'Kann denn Liebe Sünde sein'), ('Heinz Rühmann', 'Ich brech die Herzen der stolzesten Frau\'n'), ('Lale Andersen', 'Lili Marleen'), ('Hans Albers', 'Auf der Reeperbahn nachts um halb eins')],
        1940: [('Rudi Schuricke', 'Capri-Fischer'), ('Hans Albers', 'La Paloma'), ('Ilse Werner', 'Wir machen Musik'), ('Lale Andersen', 'Lili Marleen'), ('Marika Rökk', 'In der Nacht ist der Mensch nicht gern alleine'), ('Hildegard Knef', 'Berlin, dein Gesicht hat Sommersprossen'), ('Bully Buhlan', 'Ich hab noch einen Koffer in Berlin')],
        1950: [('Freddy Quinn', 'Heimweh'), ('Caterina Valente', 'Ganz Paris träumt von der Liebe'), ('Peter Kraus', 'Sugar Baby'), ('Cornelia Froboess', 'Pack die Badehose ein'), ('Fred Bertelmann', 'Der lachende Vagabund'), ('Freddy Quinn', 'Die Gitarre und das Meer'), ('Ted Herold', 'Moonlight'), ('Margot Eskens', 'Tiritomba')],
        1960: [('Drafi Deutscher', 'Marmor, Stein und Eisen bricht'), ('Hildegard Knef', "Für mich soll's rote Rosen regnen"), ('Roy Black', 'Ganz in Weiß'), ('Manuela', 'Schuld war nur der Bossa Nova'), ('Freddy Quinn', 'Junge, komm bald wieder'), ('Alexandra', 'Mein Freund der Baum'), ('Marlene Dietrich', 'Sag mir, wo die Blumen sind'), ('The Rattles', 'Come On and Sing')],
        1970: [('Kraftwerk', 'Autobahn'), ('Kraftwerk', 'Das Model'), ('Boney M.', 'Daddy Cool'), ('Nina Hagen Band', 'TV-Glotzer'), ('Udo Lindenberg', 'Andrea Doria'), ('CAN', 'Vitamin C'), ('NEU!', 'Hallogallo'), ('Silver Convention', 'Fly, Robin, Fly')],
        1980: [('Nena', '99 Luftballons'), ('Trio', 'Da Da Da'), ('Alphaville', 'Big in Japan'), ('Modern Talking', "You're My Heart, You're My Soul"), ('Peter Schilling', 'Major Tom'), ('Herbert Grönemeyer', 'Männer'), ('Scorpions', 'Rock You Like a Hurricane'), ('Die Ärzte', 'Westerland')],
        1990: [('Scorpions', 'Wind of Change'), ('Die Fantastischen Vier', 'Die da!?!'), ('Rammstein', 'Du hast'), ('SNAP!', 'Rhythm Is a Dancer'), ('Lou Bega', 'Mambo No. 5'), ('Die Toten Hosen', 'Zehn kleine Jägermeister'), ('Fettes Brot', 'Jein'), ('Sarah Connor', "Let's Get Back to Bed - Boy!")],
        2000: [('Tokio Hotel', 'Durch den Monsun'), ('Wir sind Helden', 'Nur ein Wort'), ('Peter Fox', 'Haus am See'), ('Juli', 'Perfekte Welle'), ('Silbermond', 'Das Beste'), ('Seeed', 'Ding'), ('Rammstein', 'Sonne'), ('Herbert Grönemeyer', 'Mensch')],
        2010: [('Helene Fischer', 'Atemlos durch die Nacht'), ('Cro', 'Easy'), ('Mark Forster', 'Au revoir'), ('AnnenMayKantereit', 'Barfuß am Klavier'), ('Namika', 'Lieblingsmensch'), ('Robin Schulz', 'Sugar'), ('Peter Fox', 'Stadtaffe'), ('Marteria', 'Lila Wolken')],
        2020: [('Nina Chuba', 'Wildberry Lillet'), ('Udo Lindenberg', 'Komet'), ('Shirin David', 'Bauch Beine Po'), ('AYLIVA', 'Sie weiß'), ('Kraftklub', 'Ein Song reicht'), ('Paula Hartmann', 'Nie verliebt'), ('Provinz', 'Zu jung'), ('Apache 207', 'Fame')],
    },
    'Russia': {
        1900: [('Фёдор Шаляпин', 'Эй, ухнем'), ('Анастасия Вяльцева', 'Гай-да тройка'), ('Варя Панина', 'Очи чёрные'), ('Леонид Собинов', 'Куда, куда вы удалились')],
        1910: [('Фёдор Шаляпин', 'Дубинушка'), ('Надежда Плевицкая', 'Ухарь-купец'), ('Варя Панина', 'Хризантемы'), ('Юрий Морфесси', 'Ямщик, не гони лошадей'), ('Анастасия Вяльцева', 'Под чарующей лаской твоей')],
        1920: [('Фёдор Шаляпин', 'Эй, ухнем'), ('Фёдор Шаляпин', 'Вдоль по Питерской'), ('Надежда Плевицкая', 'Замело тебя снегом, Россия'), ('Леонид Утёсов', 'Бублички'), ('Фёдор Шаляпин', 'Элегия')],
        1930: [('Леонид Утёсов', 'Сердце'), ('Леонид Утёсов', 'У самовара'), ('Вадим Козин', 'Осень'), ('Пётр Лещенко', 'Чубчик'), ('Любовь Орлова', 'Широка страна моя родная'), ('Клавдия Шульженко', 'Записка'), ('Изабелла Юрьева', 'Саша'), ('Александр Вертинский', 'В степи молдаванской')],
        1940: [('Клавдия Шульженко', 'Синий платочек'), ('Марк Бернес', 'Тёмная ночь'), ('Леонид Утёсов', 'Одессит Мишка'), ('Клавдия Шульженко', 'Давай закурим'), ('Марк Бернес', 'Шаланды, полные кефали'), ('Лидия Русланова', 'Валенки'), ('Георгий Виноградов', 'В лесу прифронтовом')],
        1950: [('Владимир Трошин', 'Подмосковные вечера'), ('Людмила Гурченко', 'Пять минут'), ('Марк Бернес', 'Когда поют солдаты'), ('Клавдия Шульженко', 'Старые письма'), ('Эдита Пьеха', 'Автобус'), ('Леонид Утёсов', 'Дорогие мои москвичи'), ('Гелена Великанова', 'Ландыши')],
        1960: [('Муслим Магомаев', 'Лучший город Земли'), ('Эдуард Хиль', 'Я очень рад'), ('Эдита Пьеха', 'Наш сосед'), ('Майя Кристалинская', 'Нежность'), ('Владимир Высоцкий', 'Песня о друге'), ('Булат Окуджава', 'Последний троллейбус'), ('Марк Бернес', 'Журавли'), ('Муслим Магомаев', 'Королева красоты')],
        1970: [('Алла Пугачёва', 'Арлекино'), ('Лев Лещенко', 'День Победы'), ('ВИА Самоцветы', 'Увезу тебя я в тундру'), ('Машина времени', 'Поворот'), ('Муслим Магомаев', 'Свадьба'), ('София Ротару', 'Лаванда'), ('Владимир Высоцкий', 'Кони привередливые'), ('Алла Пугачёва', 'Всё могут короли')],
        1980: [('Кино', 'Группа крови'), ('Алла Пугачёва', 'Миллион алых роз'), ('Наутилус Помпилиус', 'Я хочу быть с тобой'), ('Земляне', 'Трава у дома'), ('Юрий Антонов', 'Крыша дома твоего'), ('Ласковый май', 'Белые розы'), ('Кино', 'Перемен'), ('Алиса', 'Моё поколение')],
        1990: [('Мумий Тролль', 'Утекай'), ('Земфира', 'Ариведерчи'), ('Сплин', 'Выхода нет'), ('Руки Вверх!', 'Крошка моя'), ('Агата Кристи', 'Как на войне'), ('ДДТ', 'Что такое осень'), ('Кино', 'Кукушка'), ('Любэ', 'Конь')],
        2000: [('t.A.T.u.', 'Я сошла с ума'), ('Звери', 'Районы-кварталы'), ('Би-2', 'Полковнику никто не пишет'), ('Земфира', 'Прогулка'), ('Дима Билан', 'Believe'), ('Ленинград', 'WWW'), ('Город 312', 'Останусь'), ('Баста', 'Моя игра')],
        2010: [('Ленинград', 'Экспонат'), ('IOWA', 'Маршрутка'), ('Монеточка', 'Каждый раз'), ('Zivert', 'Life'), ('Элджей', 'Розовое вино'), ('Полина Гагарина', 'Кукушка'), ('Сплин', 'Оркестр'), ('MARUV', 'Drunk Groove')],
        2020: [('Zivert', 'CREDO'), ('Miyagi & Andy Panda', 'Kosandra'), ('ANNA ASTI', 'Царица'), ('JONY', 'Комета'), ('Дора', 'Втюрилась'), ('Мумий Тролль', 'Лето без интернета'), ('Баста', 'Сансара'), ('Монеточка', 'Это было в России')],
    },
}

# thin decades, filled from an artist-by-artist sweep of each store
SWEPT = {
    'France': {
        1900: [('Félix Mayol', 'La Matchiche'), ('Yvette Guilbert', 'Le fiacre'), ('Polin', "L'anatomie du conscrit"), ('Fréhel', "C'est une gosse (1909)")],
        1910: [('Félix Mayol', 'A la Martinique'), ('Yvette Guilbert', 'Le cycle du vin'), ('Fragson', 'Je connais une blonde'), ('Félix Mayol', "Elle vendait des p'tits gâteaux"), ('Yvette Guilbert', 'Le Roi a fait battre tambour'), ('Fragson', "En avant les p'tits gars"), ('Félix Mayol', 'Bou dou ba da bouh !')],
    },
    'Spain': {
        1910: [('La Niña de los Peines', 'Alegría: Segunda Parte (Le Di un Duro al Barquero) [with Luis Molina]'), ('La Niña de los Peines', 'Alegría (Que Borreguito) [with Luis Molina]')],
        1920: [('Miguel Fleta', 'Te quiero (Jota de El Trust de los Tenorios)')],
        1930: [('Raquel Meller', 'Nena (1993 Remastered)'), ('Angelillo', 'Mirabrás: ¿A Mí Qué Me Importa? (feat. Luis Yance)'), ('Imperio Argentina', 'Falsa Moneda')],
        1940: [('Pepe Marchena', 'Mi Colombiana (Colombiana) [feat. Rafael Nogales]'), ('Estrellita Castro', 'María de la "O"'), ('Carlos Montoya', 'Seguiriya'), ('Manolo Caracol', 'Salen a siete mujeres (Alegrías) [feat. Paco Aguilera]')],
    },
    'Germany': {
        1920: [('Otto Reutter', 'Wie reizend sind die Frauen'), ('Claire Waldoff', 'Raus mit den Männern'), ('Marek Weber', 'Wenn Du Treulost Bist/When You Are Faithful 1929'), ('Max Hansen', 'Und als der Herrgott Mai gemacht'), ('Otto Reutter', "Alles weg'n de Leut'")],
        1940: [('Ilse Werner', 'Wer Pfeift Was'), ('Evelyn Künneke', 'Egon'), ('Rudi Schuricke', 'Auf Wiedersehen')],
    },
    'Russia': {
        1940: [('Георгий Виноградов', 'Элегия'), ('Георгий Виноградов', "Vy Ne Pridyote Vnov (You Won't Come Again)")],
        1950: [('Гелена Великанова', 'Красивая девочка Лида'), ('Владимир Трошин', 'Отчего, почему (Из к/ф "Повесть о первой любви")'), ('Людмила Гурченко', 'Московские бульвары (Из к/ф "О Москве и москвичах")'), ('Гелена Великанова', 'Песенка молодых соседей'), ('Владимир Трошин', 'Тишина')],
        1960: [('Майя Кристалинская', 'А снег идёт'), ('Муслим Магомаев', 'Синяя вечность'), ('Эдита Пьеха', 'Я иду и пою'), ('Эдуард Хиль', 'Человек из дома вышел')],
        1970: [('Валерий Ободзинский', 'Ташкент'), ('Алла Пугачёва', 'Не отрекаются любя'), ('Анна Герман', 'А он мне нравится'), ('Весёлые ребята', 'В Последний Раз')],
    },
}
for _country, _decades in SWEPT.items():
    for _decade, _rows in _decades.items():
        EUROPE[_country].setdefault(_decade, []).extend(_rows)

# second pass for decades that came up short
EXTRA = {
    'France': {2020: [('Santa', 'Popcorn salé'), ('Slimane', 'Mon amour'), ('Hoshi', 'Amour censure'), ('Louane', 'Secret')]},
    'Germany': {1950: [('Bill Ramsey', 'Souvenirs'), ('Freddy Quinn', 'Unter fremden Sternen'), ('Caterina Valente', 'Wo meine Sonne scheint')],
                2010: [('Sido', 'Astronaut'), ('Max Giesinger', '80 Millionen')]},
    'Russia': {2010: [('Little Big', 'Skibidi'), ('Мот', 'Капкан'), ('Нюша', 'Выше'), ('Serebro', 'Mama Lover'), ('HammAli & Navai', 'Хочешь, я к тебе приеду'), ('Полина Гагарина', 'Спектакль окончен')],
               2020: [('INSTASAMKA', 'За деньги да'), ('ANNA ASTI', 'По барам'), ('Хабиб', 'Ягода малинка'), ('Ваня Дмитриенко', 'Венера-Юпитер'), ('Клава Кока', 'Покинула чат'), ('Mona', 'Не отпускай')]},
    'Spain': {1920: [('Raquel Meller', 'Flor del mal')]},
}
for _country, _decades in EXTRA.items():
    for _decade, _rows in _decades.items():
        EUROPE[_country].setdefault(_decade, []).extend(_rows)


# the United Kingdom: its first list was short, so a second, larger one from the 1950s onward
UK_MORE = {
    1950: [('Lita Roza', 'How Much Is That Doggie in the Window'), ('Tommy Steele', 'Singing the Blues'), ('Frankie Vaughan', 'Green Door'), ('Cliff Richard', 'Living Doll'), ('Marty Wilde', 'Endless Sleep'), ('Shirley Bassey', 'Kiss Me, Honey Honey, Kiss Me'), ('Lonnie Donegan', 'Cumberland Gap'), ('Russ Conway', 'Side Saddle'), ('Alma Cogan', 'Dreamboat'), ('Winifred Atwell', "Let's Have Another Party"), ('Humphrey Lyttelton', 'Bad Penny Blues'), ('The Goons', 'The Ying Tong Song'), ('Michael Holliday', 'The Story of My Life'), ('Dickie Valentine', 'Christmas Alphabet')],
    1960: [('The Beatles', 'A Day in the Life'), ('The Beatles', 'Yesterday'), ('The Who', 'My Generation'), ('Dusty Springfield', 'I Only Want to Be with You'), ('The Zombies', "She's Not There"), ('The Animals', 'The House of the Rising Sun'), ('Small Faces', 'Itchycoo Park'), ('Cream', 'Sunshine of Your Love'), ('Pink Floyd', 'See Emily Play'), ('Led Zeppelin', 'Whole Lotta Love'), ('Procol Harum', 'A Whiter Shade of Pale'), ('The Kinks', 'You Really Got Me'), ('Petula Clark', 'Downtown'), ('Tom Jones', "It's Not Unusual"), ('The Troggs', 'Wild Thing')],
    1970: [('Queen', 'Bohemian Rhapsody'), ('Led Zeppelin', 'Stairway to Heaven'), ('Pink Floyd', 'Wish You Were Here'), ('David Bowie', 'Starman'), ('Elton John', 'Rocket Man'), ('T. Rex', 'Get It On'), ('Rod Stewart', 'Maggie May'), ('The Clash', 'London Calling'), ('Black Sabbath', 'Paranoid'), ('Roxy Music', 'Virginia Plain'), ('Elvis Costello', 'Alison'), ('Ian Dury', 'Hit Me with Your Rhythm Stick'), ('The Jam', 'In the City'), ('Derek & The Dominos', 'Layla'), ('Kate Bush', 'The Man with the Child in His Eyes')],
    1980: [('Depeche Mode', "Just Can't Get Enough"), ('Duran Duran', 'Rio'), ('Culture Club', 'Karma Chameleon'), ('Eurythmics', 'Sweet Dreams (Are Made of This)'), ('George Michael', 'Careless Whisper'), ('Wham!', 'Last Christmas'), ('The Police', 'Every Breath You Take'), ('David Bowie', "Let's Dance"), ('Tears for Fears', 'Everybody Wants to Rule the World'), ('Pet Shop Boys', 'West End Girls'), ('Kate Bush', 'Running Up That Hill (A Deal with God)'), ('Joy Division', 'Love Will Tear Us Apart'), ('Madness', 'Our House'), ('The Specials', 'Ghost Town'), ('Soft Cell', 'Tainted Love'), ('Spandau Ballet', 'True')],
    1990: [('Spice Girls', 'Wannabe'), ('Blur', 'Song 2'), ('Pulp', 'Common People'), ('The Verve', 'Bitter Sweet Symphony'), ('The Prodigy', 'Firestarter'), ('Radiohead', 'Creep'), ('Portishead', 'Glory Box'), ('Underworld', 'Born Slippy .NUXX'), ('Robbie Williams', 'Angels'), ('Take That', 'Back for Good'), ('Primal Scream', 'Loaded'), ('The Chemical Brothers', 'Block Rockin\' Beats'), ('Massive Attack', 'Teardrop'), ('Oasis', 'Live Forever')],
    2000: [('Coldplay', 'Yellow'), ('Arctic Monkeys', 'I Bet You Look Good on the Dancefloor'), ('Gorillaz', 'Feel Good Inc.'), ('Amy Winehouse', 'Rehab'), ('Kate Nash', 'Foundations'), ('The Streets', 'Dry Your Eyes'), ('Lily Allen', 'Smile'), ('Franz Ferdinand', 'Take Me Out'), ('Muse', 'Supermassive Black Hole'), ('Kaiser Chiefs', 'I Predict a Riot'), ('Coldplay', 'Clocks'), ('The Libertines', "Can't Stand Me Now"), ('Dizzee Rascal', 'Dirty Cash')],
    2010: [('Ed Sheeran', 'Shape of You'), ('Adele', 'Hello'), ('One Direction', 'What Makes You Beautiful'), ('Ellie Goulding', 'Lights'), ('Mumford & Sons', 'I Will Wait'), ('Sam Smith', 'Stay with Me'), ('Harry Styles', 'Sign of the Times'), ('Dua Lipa', 'New Rules'), ('Skepta', 'Shutdown'), ("Rag'n'Bone Man", 'Human'), ('Calvin Harris', 'Summer'), ('Disclosure', 'Latch'), ('Bastille', 'Pompeii'), ('Lewis Capaldi', 'Someone You Loved')],
    2020: [('Harry Styles', 'As It Was'), ('Dua Lipa', 'Houdini'), ('Central Cee', 'Doja'), ('Jessie Ware', 'Free Yourself'), ('Wet Leg', 'Chaise Longue'), ('Sam Fender', 'Seventeen Going Under'), ('Ed Sheeran', 'Bad Habits'), ('Adele', 'Easy on Me'), ('Lewis Capaldi', 'Wish You the Best'), ('Rina Sawayama', 'This Hell'), ('Stormzy', 'Mel Made Me Do It'), ('Sampha', 'Spirit 2.0')],
}
EUROPE.setdefault('United Kingdom', {})
for _decade, _rows in UK_MORE.items():
    EUROPE['United Kingdom'].setdefault(_decade, []).extend(_rows)

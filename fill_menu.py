from online_restaurant_db import Session, Menu

menu_positions = [
    # Україна
    Menu(name="Борщ з пампушками", weight="400г", ingredients="буряк, капуста, свинина, часник, сметана", description="Класичний український борщ з ароматними пампушками.", price=120, active=True, file_name="borsch.png"),
    Menu(name="Вареники з картоплею", weight="300г", ingredients="борошно, картопля, цибуля", description="Домашні вареники з пюре та смаженою цибулькою.", price=95, active=True, file_name="varenyky.png"),
    Menu(name="Деруни зі сметаною", weight="250г", ingredients="картопля, яйця, борошно, сметана", description="Золотисті деруни, подані зі сметанкою.", price=85, active=True, file_name="deruny.png"),

    # Польща
    Menu(name="Журек", weight="350г", ingredients="житній квас, ковбаса, яйце, часник", description="Пікантний польський суп на заквасці.", price=110, active=True, file_name="zurek.png"),
    Menu(name="Бігос", weight="400г", ingredients="капуста, м'ясо, чорнослив, спеції", description="Ситна капустяна страва з м’ясом та прянощами.", price=130, active=True, file_name="bigos.png"),

    # Німеччина
    Menu(name="Баварські ковбаски", weight="300г", ingredients="свинина, гірчиця, зелень", description="Смажені ковбаски зі спеціями, подані з гірчицею.", price=160, active=True, file_name="wurst.png"),
    Menu(name="Шніцель по-віденськи", weight="350г", ingredients="свинина, паніровка, лимон", description="Хрусткий шніцель із золотистою скоринкою.", price=180, active=True, file_name="schnitzel.png"),

    # Франція
    Menu(name="Круасан", weight="120г", ingredients="тісто, масло", description="Свіжоспечений хрусткий круасан.", price=60, active=True, file_name="croissant.png"),
    Menu(name="Рататуй", weight="300г", ingredients="баклажан, кабачок, томати, зелень", description="Овочева страва з Провансу.", price=115, active=True, file_name="ratatouille.png"),
    Menu(name="Крем-брюле", weight="150г", ingredients="вершки, ваніль, карамель", description="Французький десерт із хрусткою скоринкою карамелі.", price=90, active=True, file_name="creme_brulee.png"),

    # Італія
    Menu(name="Паста Карбонара", weight="350г", ingredients="макарони, яйце, бекон, сир", description="Класична італійська карбонара.", price=140, active=True, file_name="carbonara.png"),
    Menu(name="Піца Маргарита", weight="400г", ingredients="помідори, моцарела, базилік", description="Традиційна неаполітанська піца.", price=160, active=True, file_name="margherita.png"),

    # Греція
    Menu(name="Гірос", weight="300г", ingredients="м'ясо, лаваш, овочі, соус цацикі", description="Грецький стріт-фуд у лаваші.", price=130, active=True, file_name="gyros.png"),
    Menu(name="Мусака", weight="350г", ingredients="баклажани, фарш, соус бешамель", description="Запіканка з баклажанами та м'ясом.", price=145, active=True, file_name="moussaka.png"),

    # Туреччина
    Menu(name="Кебаб", weight="300г", ingredients="мариноване м'ясо, спеції, овочі", description="Соковитий кебаб зі східним ароматом.", price=150, active=True, file_name="kebab.png"),
    Menu(name="Пахлава", weight="150г", ingredients="горіхи, мед, тісто філо", description="Солодка східна випічка з медовим сиропом.", price=75, active=True, file_name="baklava.png"),

    # Японія
    Menu(name="Рамен", weight="400г", ingredients="локшина, бульйон, яйце, м'ясо", description="Азійський суп з локшиною та ароматним бульйоном.", price=165, active=True, file_name="ramen.png"),
    Menu(name="Суші асорті", weight="300г", ingredients="рис, норі, лосось, огірок", description="Набір з декількох класичних суші.", price=190, active=True, file_name="sushi.png"),

    # Корея
    Menu(name="Кімчі", weight="200г", ingredients="пекінська капуста, часник, чилі", description="Пряна корейська закуска з ферментованої капусти.", price=70, active=True, file_name="kimchi.png"),
    Menu(name="Булгогі", weight="300г", ingredients="яловичина, соєвий соус, цибуля", description="Смажене м’ясо з корейськими спеціями.", price=155, active=True, file_name="bulgogi.png"),

    # Китай
    Menu(name="Пельмені по-китайськи", weight="250г", ingredients="тесто, свинина, імбир", description="Варені китайські пельмені зі свининою.", price=110, active=True, file_name="dumplings.png"),
    Menu(
    name="Кисло-солодка курка",
    weight="300g",
    ingredients="Курка, болгарський перець, ананас, кисло-солодкий соус, кунжут, зелена цибуля",
    description="Обсмажені шматочки курки у густому кисло-солодкому соусі з ананасами, кунжутом та свіжою зеленою цибулею.",
    price=240,
    active=True,
    file_name="sweet_sour_chicken.png"
)
]

with Session() as session:
    session.add_all(menu_positions)
    session.commit()
    print("Страви з усіх маршрутів додано")

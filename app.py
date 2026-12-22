# How Stock Prices Are Set - lessons and mini-simulations
from browser import document, window
import random

# only touch saved data when the browser allows it
CAN_SAVE = window.navigator.cookieEnabled
if CAN_SAVE:
    from browser.local_storage import storage

LAST = 16
STARS = 14


# ---------- small helpers ----------
def button(name, label):
    return "<button id='" + name + "'>" + label + "</button>"


def slider(name, label, low, high, value):
    text = "<label>" + label + ": <b id='" + name + "_v'>" + str(value) + "</b></label>"
    text += "<input type='range' id='" + name + "' min='" + str(low) + "'"
    text += " max='" + str(high) + "' value='" + str(value) + "'>"
    return text


def bar(label, percent):
    text = "<div class='row'><span class='name'>" + label + "</span>"
    text += "<span class='track'><span class='fill' style='width:" + str(round(percent)) + "%'></span></span>"
    text += "<span class='num'>" + str(round(percent)) + "%</span></div>"
    return text


def read(name):
    value = int(document[name].value)
    document[name + "_v"].text = str(value)
    return value


def show(name, text):
    document[name].html = text


def on(name, kind, function):
    document[name].bind(kind, function)


def put(name, value):
    document["bar"].attrs["data-" + name] = str(value)


def get(name):
    return document["bar"].attrs["data-" + name]


def number_of(name):
    return int(get(name))


def add(name, amount):
    put(name, number_of(name) + amount)


def save(key, value):
    if CAN_SAVE:
        storage["stocks_" + key] = str(value)


def load(key, other):
    if CAN_SAVE:
        return storage.get("stocks_" + key, other)
    return other


def commas(number):
    if number < 1000:
        return str(number)
    rest = number % 1000
    text = ""
    if rest < 100:
        text += "0"
    if rest < 10:
        text += "0"
    return commas(number // 1000) + "," + text + str(rest)


def dollars(value):
    cents = round(value * 100)
    sign = ""
    if cents < 0:
        sign = "-"
        cents = -cents
    rest = cents % 100
    text = sign + "$" + commas(cents // 100) + "."
    if rest < 10:
        text += "0"
    return text + str(rest)


def more(title, text):
    return "<details><summary>" + title + "</summary><p>" + text + "</p></details>"


def stat(big, small):
    return "<div><b>" + big + "</b>" + small + "</div>"


def mission(key, text):
    box = "<div id='mission' class='mission"
    if get("star_" + key) == "1":
        box += " done'><span id='mstar'>&#9733; Challenge complete: </span>"
    else:
        box += "'><span id='mstar'>&#9734; Challenge: </span>"
    return box + text + "</div>"


def win(key):
    if get("star_" + key) != "1":
        put("star_" + key, 1)
        add("stars", 1)
        save("star_" + key, 1)
        count_stars()
        confetti()
    document["mission"].class_name = "mission done"
    document["mstar"].html = "&#9733; Challenge complete: "


# ---------- chapter names ----------
def mission_key(number):
    if number == 0:
        return "share"
    if number == 1:
        return "deal"
    if number == 2:
        return "book"
    if number == 3:
        return "sd"
    if number == 4:
        return "news"
    if number == 5:
        return "worth"
    if number == 6:
        return "rates"
    if number == 7:
        return "mood"
    if number == 8:
        return "walk"
    if number == 9:
        return "split"
    if number == 10:
        return "spread"
    if number == 11:
        return "market"
    if number == 12:
        return "myth"
    return "quiz"


def page_key(number):
    if number == 0 or number == 15:
        return ""
    return mission_key(number - 1)


def chapter_name(number):
    if number == 0:
        return "Start"
    elif number == 1:
        return "What is a share?"
    elif number == 2:
        return "Two people, one deal"
    elif number == 3:
        return "The order book"
    elif number == 4:
        return "Buyers vs sellers"
    elif number == 5:
        return "News and expectations"
    elif number == 6:
        return "What a company is worth"
    elif number == 7:
        return "Interest rates"
    elif number == 8:
        return "Crowd mood"
    elif number == 9:
        return "Can you beat a coin?"
    elif number == 10:
        return "Splits and size"
    elif number == 11:
        return "The market maker"
    elif number == 12:
        return "Run the market"
    elif number == 13:
        return "Myth or fact"
    elif number == 14:
        return "Final quiz"
    return "The big picture"


def part(number):
    if number == 0:
        return "Welcome"
    elif number <= 4:
        return "Part 1: The basics"
    elif number <= 8:
        return "Part 2: What moves a price"
    elif number <= 12:
        return "Part 3: Hands-on markets"
    return "Part 4: Show what you know"


# ---------- look and feel ----------
def banner(number):
    if number == 0:
        show("banner", "")
        return
    text = "<div class='banner'><span class='part'>" + part(number) + "</span>"
    text += "<span>Chapter " + str(number) + " of " + str(LAST - 1) + "</span></div>"
    show("banner", text)


def count_stars():
    document["pill"].html = "&#9733; " + get("stars") + "<small>/" + str(STARS) + "</small>"


def confetti():
    show("fx", "")


def chart(count, line):
    low = line
    high = line
    for i in range(count):
        value = float(get("h" + str(i)))
        if value < low:
            low = value
        if value > high:
            high = value
    low = low - 4
    high = high + 4
    span = high - low
    step = 0
    if count > 1:
        step = 254 / (count - 1)
    svg = "<svg viewBox='0 0 300 190'>"
    svg += "<defs><linearGradient id='fu' x1='0' y1='0' x2='0' y2='1'><stop offset='0' class='gu'/><stop offset='1' class='gz'/></linearGradient>"
    svg += "<linearGradient id='fd' x1='0' y1='0' x2='0' y2='1'><stop offset='0' class='gd'/><stop offset='1' class='gz'/></linearGradient></defs>"
    for g in range(4):
        y = 20 + g * 45
        label = high - span * g / 3
        svg += "<line class='grid' x1='8' y1='" + str(y) + "' x2='262' y2='" + str(y) + "'/>"
        svg += "<text class='axis' x='294' y='" + str(y + 3) + "'>$" + str(round(label)) + "</text>"
    ref = 155 - (line - low) / span * 135
    svg += "<line class='ref' x1='8' y1='" + str(round(ref, 1)) + "' x2='262' y2='" + str(round(ref, 1)) + "'/>"
    points = ""
    first = float(get("h0"))
    last = first
    for i in range(count):
        value = float(get("h" + str(i)))
        last = value
        points += str(round(8 + i * step, 1)) + "," + str(round(155 - (value - low) / span * 135, 1)) + " "
    cls = "up"
    fill = "fu"
    if last < first:
        cls = "down"
        fill = "fd"
    end_x = round(8 + (count - 1) * step, 1)
    svg += "<polygon points='" + points + str(end_x) + ",155 8,155' fill='url(#" + fill + ")'/>"
    svg += "<polyline class='price " + cls + "' points='" + points + "'/>"
    end_y = 155 - (last - low) / span * 135
    svg += "<circle class='dot " + cls + "' cx='" + str(end_x) + "' cy='" + str(round(end_y, 1)) + "' r='4'/>"
    svg += "<text class='axis' x='262' y='185'>day " + str(count - 1) + "</text>"
    return svg + "</svg>"


def flat(count, price):
    for i in range(count):
        put("h" + str(i), price)


def delta(before, after):
    change = (after - before) / before * 100
    cls = "delta up"
    sign = "+"
    if change < 0:
        cls = "delta down"
        sign = ""
    return "<span class='" + cls + "'>" + sign + str(round(change, 1)) + "%</span>"


# ---------- start and menu ----------
def start_page():
    text = "<h1>Who sets the price of a stock?</h1>"
    text += "<p class='big'>Start with one slice of a company and end up running a tiny market of your own.</p>"
    text += "<p>There are " + str(LAST - 1) + " short chapters and " + str(STARS) + " challenges worth a star each. Plan on about 15 minutes.</p>"
    for number in range(1, LAST):
        if part(number) != part(number - 1):
            text += "<h3>" + part(number) + "</h3>"
        text += "<div class='toc'><span>" + str(number) + "</span><span>" + chapter_name(number) + "</span></div>"
    text += button("menu2", "Jump to a chapter")
    text += "<p class='note'>This is for learning only. It is not investing advice, and every number here is a toy.</p>"
    return text


def show_menu():
    text = "<h2>Chapters</h2><p class='note'>Jump anywhere. A gold star marks a finished challenge.</p>"
    for number in range(LAST):
        if part(number) != part(number - 1) and number > 0:
            text += "<h3>" + part(number) + "</h3>"
        star = ""
        key = page_key(number)
        if key != "":
            if get("star_" + key) == "1":
                star = "<span class='won'>&#9733;</span>"
            else:
                star = "<span class='todo'>&#9734;</span>"
        text += "<button class='item tile' id='c" + str(number) + "' value='" + str(number) + "'>"
        text += "<span class='mini'>" + str(number) + "</span><span class='name2'>" + chapter_name(number) + "</span>" + star + "</button>"
    text += button("wipe", "Erase my stars")
    show("banner", "")
    show("app", text)
    document["where"].text = "Chapters"
    for number in range(LAST):
        on("c" + str(number), "click", jump)
    on("wipe", "click", wipe)
    document["scroll"].scrollTop = 0


def menu_page(event):
    show_menu()


def jump(event):
    put("page", event.currentTarget.value)
    draw()


def load_stars():
    put("stars", 0)
    for number in range(STARS):
        key = mission_key(number)
        put("star_" + key, load("star_" + key, "0"))
        if get("star_" + key) == "1":
            add("stars", 1)


def wipe(event):
    for number in range(STARS):
        save("star_" + mission_key(number), 0)
    load_stars()
    count_stars()
    show_menu()


# ---------- 1: what is a share ----------
def share_page():
    text = "<h2>What is a share?</h2>"
    text += "<p>A company can be cut into equal slices called <b>shares</b>. Own one and you own a small slice of the company and a small slice of its future profits.</p>"
    text += "<p>This company has <b>100 shares</b>. Choose how many you own and what one share costs.</p>"
    text += slider("own", "Shares you own", 0, 100, 25)
    text += slider("cost", "Price of one share ($)", 10, 100, 30)
    text += "<div id='out'></div>"
    text += more("Who decides the price of one share?", "Nobody just picks it. It comes from people agreeing to trade, which is what the next chapters show. Here you set it by hand so the math is easy to see.")
    text += mission("share", "Make your slice worth exactly $1,000.")
    return text


def update_share():
    own = read("own")
    cost = read("cost")
    svg = "<svg viewBox='0 0 300 190'>"
    for i in range(100):
        x = 20 + (i % 10) * 26
        y = 12 + (i // 10) * 17
        cls = "slice"
        if i < own:
            cls = "slice mine"
        svg += "<rect class='" + cls + "' x='" + str(x) + "' y='" + str(y) + "' width='22' height='13' rx='4'/>"
    svg += "</svg>"
    text = svg + "<div class='stats'>" + stat(str(own) + "%", "of the company")
    text += stat(dollars(100 * cost), "whole company") + stat(dollars(own * cost), "your slice") + "</div>"
    text += "<p class='math'>100 shares x " + dollars(cost) + " = " + dollars(100 * cost) + "<br>" + str(own) + " shares x " + dollars(cost) + " = " + dollars(own * cost) + "</p>"
    show("out", text)
    if own * cost == 1000:
        win("share")


def share_changed(event):
    update_share()


# ---------- 2: two people, one deal ----------
def buyer_max(number):
    if number == 1:
        return 12
    elif number == 2:
        return 18
    elif number == 3:
        return 25
    elif number == 4:
        return 30
    elif number == 5:
        return 34
    elif number == 6:
        return 40
    elif number == 7:
        return 47
    elif number == 8:
        return 55
    elif number == 9:
        return 60
    return 70


def deal_page():
    put("best_deal", 0)
    text = "<h2>Two people, one deal</h2>"
    text += "<p>You have shares to sell. Ten shoppers each have a top price in mind, but you can't see it. Set your asking price. A shopper buys if your price is at or below what they would pay.</p>"
    text += slider("ask", "Your asking price ($)", 5, 80, 50)
    text += "<div id='out'></div>"
    text += "<p>Ask too much and nobody buys. Ask too little and everyone buys, but you leave money on the table. A market price is the point where buyers and sellers meet.</p>"
    text += mission("deal", "Find the asking price that makes you the most money.")
    return text


def update_deal():
    price = read("ask")
    sold = 0
    faces = ""
    for number in range(1, 11):
        if buyer_max(number) >= price:
            sold += 1
            faces += "<span class='face buy'>buys</span>"
        else:
            faces += "<span class='face pass'>passes</span>"
    money = sold * price
    if money > number_of("best_deal"):
        put("best_deal", money)
    text = "<div class='faces'>" + faces + "</div>"
    text += "<p class='big'><b>" + str(sold) + " of 10</b> shoppers buy at " + dollars(price) + ". You collect <b>" + dollars(money) + "</b>.</p>"
    text += "<p class='note'>Best total so far: " + dollars(number_of("best_deal")) + "</p>"
    show("out", text)
    if money == 210:
        win("deal")


def deal_changed(event):
    update_deal()


# ---------- 3: the order book ----------
def reset_book():
    for level in range(1, 5):
        put("a" + str(level), 5)
        put("b" + str(level), 5)
    put("last", 100)
    put("fills", "Nothing has traded yet.")


def book_row(price, quantity, kind):
    text = "<div class='brow'><span class='bp'>$" + str(price) + "</span>"
    text += "<span class='btrack'><span class='bfill " + kind + "' style='width:" + str(quantity * 20) + "%'></span></span>"
    text += "<span class='bq'>" + str(quantity) + "</span></div>"
    return text


def best_ask():
    for level in range(1, 5):
        if number_of("a" + str(level)) > 0:
            return 100 + level
    return 0


def best_bid():
    for level in range(1, 5):
        if number_of("b" + str(level)) > 0:
            return 100 - level
    return 0


def render_book():
    text = "<div class='book'><p class='blabel'>Offers to sell (asks)</p>"
    for n in range(4):
        level = 4 - n
        text += book_row(100 + level, number_of("a" + str(level)), "ask")
    text += "<div class='lastline'>Last trade: <b>" + dollars(number_of("last")) + "</b></div>"
    for level in range(1, 5):
        text += book_row(100 - level, number_of("b" + str(level)), "bid")
    text += "<p class='blabel'>Offers to buy (bids)</p></div>"
    ask = best_ask()
    bid = best_bid()
    if ask == 0 or bid == 0:
        text += "<p class='note'>One side of the book is empty.</p>"
    else:
        text += "<p class='note'>Best bid $" + str(bid) + ", best ask $" + str(ask) + ". The gap between them is $" + str(ask - bid) + ".</p>"
    text += "<p>" + get("fills") + "</p>"
    show("book", text)
    if number_of("last") >= 103:
        win("book")


def book_page():
    reset_book()
    text = "<h2>The order book</h2>"
    text += "<p>On a real exchange, every buyer and seller leaves an offer. Sellers list the lowest price they will take (an <b>ask</b>). Buyers list the highest they will pay (a <b>bid</b>). Bar length is how many shares are offered.</p>"
    text += "<p>A trade happens when someone takes the other side's best offer. <b>The price you see is just the last deal.</b></p>"
    text += slider("size", "Order size (shares)", 1, 20, 4)
    text += button("buy", "Buy now") + button("sell", "Sell now") + button("refill", "Refill book")
    text += "<div id='book'></div>"
    text += more("Why not just buy at one price?", "A big order uses up the cheap offers first, then has to reach for the next price. So the average price you pay can be worse than the first price you saw. That is one way big orders move a market.")
    text += mission("book", "Push the last trade up to $103 or higher.")
    return text


def buy_now(event):
    need = read("size")
    wanted = need
    spent = 0
    fills = ""
    for level in range(1, 5):
        have = number_of("a" + str(level))
        if need > 0 and have > 0:
            took = have
            if have >= need:
                took = need
            put("a" + str(level), have - took)
            need = need - took
            put("last", 100 + level)
            spent += took * (100 + level)
            fills += str(took) + " at $" + str(100 + level) + ". "
    got = wanted - need
    if got == 0:
        put("fills", "No sellers left. Nothing was bought.")
    else:
        text = "You bought " + str(got) + ": " + fills
        text += "Average price " + dollars(spent / got) + "."
        if need > 0:
            text += " " + str(need) + " went unfilled because the sellers ran out."
        put("fills", text)
    render_book()


def sell_now(event):
    need = read("size")
    wanted = need
    earned = 0
    fills = ""
    for level in range(1, 5):
        have = number_of("b" + str(level))
        if need > 0 and have > 0:
            took = have
            if have >= need:
                took = need
            put("b" + str(level), have - took)
            need = need - took
            put("last", 100 - level)
            earned += took * (100 - level)
            fills += str(took) + " at $" + str(100 - level) + ". "
    got = wanted - need
    if got == 0:
        put("fills", "No buyers left. Nothing was sold.")
    else:
        text = "You sold " + str(got) + ": " + fills
        text += "Average price " + dollars(earned / got) + "."
        if need > 0:
            text += " " + str(need) + " went unsold because the buyers ran out."
        put("fills", text)
    render_book()


def refill_book(event):
    reset_book()
    render_book()


def size_changed(event):
    read("size")


# ---------- 4: buyers vs sellers ----------
def sd_page():
    flat(21, 100.0)
    text = "<h2>Buyers vs sellers</h2>"
    text += "<p>Here is the heart of it. When more people want to buy than sell, buyers compete and the price rises. When more want to sell, sellers compete and it falls.</p>"
    text += slider("buyers", "Eager buyers", 0, 100, 50)
    text += slider("sellers", "Eager sellers", 0, 100, 50)
    text += "<p id='lean' class='big'></p>" + button("run", "Run 20 days")
    text += "<div id='out'></div>"
    text += more("Why doesn't it rise forever?", "As the price climbs, some buyers back off and new sellers show up who think it is a good time to sell. The two sides drift back toward balance. Here you hold the crowd fixed to see the push clearly.")
    text += mission("sd", "Get the price above $150 within 20 days.")
    return text


def update_sd():
    buyers = read("buyers")
    sellers = read("sellers")
    if buyers > sellers:
        show("lean", "More buyers than sellers: the pressure is <b>up</b>.")
    elif sellers > buyers:
        show("lean", "More sellers than buyers: the pressure is <b>down</b>.")
    else:
        show("lean", "Evenly matched: the price mostly drifts sideways.")
    show("out", chart(21, 100))


def sd_changed(event):
    update_sd()


def run_sd(event):
    buyers = read("buyers")
    sellers = read("sellers")
    price = 100.0
    put("h0", price)
    for day in range(1, 21):
        price = price + (buyers - sellers) / 10 + random.randint(-2, 2)
        if price < 1:
            price = 1.0
        put("h" + str(day), price)
    text = chart(21, 100) + "<p class='big'>After 20 days: <b>" + dollars(price) + "</b> " + delta(100, price) + "</p>"
    show("out", text)
    if price > 150:
        win("sd")


# ---------- 5: news and expectations ----------
def news_page():
    text = "<h2>News and expectations</h2>"
    text += "<p>A company's stock sits at $50. Last quarter it earned 100 cents a share. Before it reports, analysts publish what they <b>expect</b>. Then the real number lands.</p>"
    text += slider("expected", "Analysts expected (cents per share)", 0, 200, 120)
    text += slider("reported", "Company reports (cents per share)", 0, 200, 110)
    text += "<div id='out'></div>"
    text += more("Why does a miss hurt if profit grew?", "By report day, the price already includes what people expected. If the news is better than expected, buyers rush in. If it is worse, even by a little, sellers do. The surprise is what moves the price, not the number alone.")
    text += mission("news", "Find a report where profit grew from last quarter but the price still fell.")
    return text


def update_news():
    expected = read("expected")
    reported = read("reported")
    change = (reported - expected) * 0.25
    after = 50 * (1 + change / 100)
    if after < 1:
        after = 1.0
    svg = "<svg viewBox='0 0 300 150'>"
    for n in range(3):
        value = 100
        label = "last quarter"
        cls = "bar"
        if n == 1:
            value = expected
            label = "expected"
        if n == 2:
            value = reported
            label = "reported"
            cls = "bar hi"
        height = value / 200 * 100
        x = 40 + n * 85
        svg += "<rect class='" + cls + "' x='" + str(x) + "' y='" + str(120 - height) + "' width='56' height='" + str(height) + "' rx='8'/>"
        svg += "<text class='barlab' x='" + str(x + 28) + "' y='137'>" + label + "</text>"
        svg += "<text class='barval' x='" + str(x + 28) + "' y='" + str(114 - height) + "'>" + str(value) + "c</text>"
    svg += "</svg>"
    text = svg
    if reported > 100:
        text += "<p>Profit <b>grew</b> from last quarter.</p>"
    else:
        text += "<p>Profit <b>did not grow</b> from last quarter.</p>"
    if reported > expected:
        text += "<p>It <b>beat</b> what people expected.</p>"
    elif reported < expected:
        text += "<p>It <b>missed</b> what people expected.</p>"
    else:
        text += "<p>It matched what people expected, so there is little surprise.</p>"
    text += "<p class='big'>Price: " + dollars(50) + " to <b>" + dollars(after) + "</b> " + delta(50, after) + "</p>"
    show("out", text)
    if reported > 100 and reported < expected:
        win("news")


def news_changed(event):
    update_news()


# ---------- 6: what a company is worth ----------
def worth_page():
    text = "<h2>What a company is worth</h2>"
    text += "<p>People buy a share for the profits it will bring. So a share is worth roughly the profits of <b>all the coming years</b>, added up. But money later is worth less than money now, so far-off profits count for less.</p>"
    text += slider("profit", "Profit per share this year ($)", 1, 10, 4)
    text += slider("grow", "Expected growth each year (%)", 0, 20, 5)
    text += "<div id='out'></div>"
    text += more("Why would two people disagree on the price?", "Nobody knows the future. One person expects 15% growth, another expects 3%. They get very different values, so one is happy to buy and the other is happy to sell. That disagreement is what keeps trading going.")
    text += mission("worth", "Make the share worth more than $100 today.")
    return text


def update_worth():
    profit = read("profit")
    growth = read("grow")
    total = 0.0
    svg = "<svg viewBox='0 0 300 170'>"
    for year in range(1, 11):
        earn = profit * (1 + growth / 100) ** year
        today = earn / (1.08 ** year)
        total += today
        height = today / 30 * 120
        x = 14 + (year - 1) * 28
        svg += "<rect class='bar' x='" + str(x) + "' y='" + str(135 - height) + "' width='22' height='" + str(round(height, 1)) + "' rx='5'/>"
        svg += "<text class='barlab' x='" + str(x + 11) + "' y='152'>" + str(year) + "</text>"
    svg += "<text class='barlab' x='150' y='166'>years from now</text></svg>"
    text = svg + "<p class='note'>Each bar is one year of profit, shrunk by 8% a year because later money is worth less.</p>"
    text += "<p class='big'>Value of one share today: <b>" + dollars(total) + "</b></p>"
    show("out", text)
    if total > 100:
        win("worth")


def worth_changed(event):
    update_worth()


# ---------- 7: interest rates ----------
def rates_page():
    text = "<h2>Interest rates</h2>"
    text += "<p>Here is a promise: <b>$8 a year for 5 years, plus $100 back at the end</b>. What is it worth today? That depends on what a safe bank account pays. If the bank pays a lot, a later promise is worth less to you now.</p>"
    text += slider("rate", "Bank interest rate (%)", 0, 12, 4)
    text += "<div id='out'></div>"
    text += more("What does this have to do with stocks?", "A stock is also a promise of future money, in the form of profits. When safe accounts pay more, those later profits look less attractive, so people tend to pay less for stocks today. That is one reason prices often react when rates change.")
    text += mission("rates", "Raise the rate until the promise is worth less than $100.")
    return text


def update_rates():
    rate = read("rate")
    growth = 1 + rate / 100
    total = 0.0
    svg = "<svg viewBox='0 0 300 170'>"
    for year in range(1, 6):
        pay = 8
        if year == 5:
            pay = 108
        today = pay / (growth ** year)
        total += today
        height = today / 110 * 115
        x = 22 + (year - 1) * 55
        svg += "<rect class='bar' x='" + str(x) + "' y='" + str(135 - height) + "' width='40' height='" + str(round(height, 1)) + "' rx='7'/>"
        svg += "<text class='barval' x='" + str(x + 20) + "' y='" + str(129 - height) + "'>" + dollars(today) + "</text>"
        svg += "<text class='barlab' x='" + str(x + 20) + "' y='152'>year " + str(year) + "</text>"
    svg += "</svg>"
    text = svg + "<p class='big'>Worth today: <b>" + dollars(total) + "</b></p>"
    if rate == 8:
        text += "<p class='note'>At 8% the bank pays exactly what the promise pays, so it is worth its face value of $100.</p>"
    show("out", text)
    if round(total * 100) < 10000:
        win("rates")


def rates_changed(event):
    update_rates()


# ---------- 8: crowd mood ----------
def mood_page():
    flat(41, 100.0)
    text = "<h2>Crowd mood</h2>"
    text += "<p>Say a share's real value stays at $100. Prices still wander, because people react to each other. If the price rose yesterday, some people pile in today, which pushes it up again. Slide to choose how much people copy the crowd.</p>"
    text += slider("copy", "How much people copy the crowd", 0, 10, 3)
    text += button("go", "Simulate 40 days")
    text += "<div id='out'></div>"
    text += more("Is this a real thing?", "Yes. Prices that run far above what a company seems worth, then collapse, are called bubbles and crashes. People disagree about how often they happen and how to spot them early, which is part of why the topic is so argued over.")
    text += mission("mood", "Create a bubble: send the price above $150.")
    return text


def run_mood(event):
    copy = read("copy")
    price = 100.0
    last = 0.0
    top = 100.0
    bottom = 100.0
    put("h0", price)
    for day in range(1, 41):
        change = random.randint(-3, 3) + copy * last / 8 + (100 - price) * 0.05
        price = price + change
        if price < 5:
            price = 5.0
        if price > 300:
            price = 300.0
        last = change
        put("h" + str(day), price)
        if price > top:
            top = price
        if price < bottom:
            bottom = price
    text = chart(41, 100) + "<p>Dashed line: the $100 value.<br>Highest: <b>" + dollars(top) + "</b>. Lowest: <b>" + dollars(bottom) + "</b>.</p>"
    if copy == 0:
        text += "<p class='note'>Nobody copies anyone, so the price stays close to its value.</p>"
    show("out", text)
    if top > 150:
        win("mood")


def mood_changed(event):
    read("copy")


def mood_start():
    show("out", chart(41, 100))


# ---------- 9: can you beat a coin ----------
def next_price(price):
    step = random.randint(1, 3)
    if random.randint(0, 1) == 1:
        return price + step
    return price - step


def start_walk():
    price = 100.0
    put("h0", price)
    for day in range(1, 31):
        price = next_price(price)
        put("h" + str(day), price)
    put("n", 31)
    put("rounds", 0)
    put("right", 0)
    put("verdict", "Pick up or down for tomorrow.")


def walk_page():
    start_walk()
    text = "<h2>Can you beat a coin?</h2>"
    text += "<p>Charts look like they hide patterns. Test that. Here is a made-up stock that moves up or down at random, like a coin flip. Guess the next move 10 times.</p>"
    text += "<div id='out'></div>"
    text += "<div id='buttons'>" + button("up", "Up") + button("down", "Down") + "</div>"
    text += "<p id='verdict' class='big'></p>"
    text += more("Are real prices pure coin flips?", "No, and that is a fair question. Real prices have some structure, and professionals work hard to find it. But gains from patterns tend to vanish once many people trade on them. Studies of professional fund managers keep finding that most trail a plain index fund over long stretches.")
    text += mission("walk", "Make all 10 guesses.")
    return text


def draw_walk():
    count = number_of("n")
    rounds = number_of("rounds")
    show("out", chart(count, 100))
    text = get("verdict") + "<br><span class='note'>Round " + str(rounds) + " of 10. Right so far: " + get("right") + ".</span>"
    if rounds == 10:
        right = number_of("right")
        text = "<b>You got " + str(right) + " of 10.</b> A coin flip averages 5. A score of 7 or more happens by pure luck about 1 time in 6, so one good run proves very little."
        text += "<br>" + button("again", "Play again")
        document["up"].disabled = True
        document["down"].disabled = True
        show("verdict", text)
        on("again", "click", walk_again)
        win("walk")
        return
    show("verdict", text)


def guess(up):
    if number_of("rounds") >= 10:
        return
    n = number_of("n")
    old = float(get("h" + str(n - 1)))
    new = next_price(old)
    put("h" + str(n), new)
    add("n", 1)
    add("rounds", 1)
    went_up = new > old
    if went_up == up:
        add("right", 1)
        put("verdict", "Right! It went " + direction(went_up) + ".")
    else:
        put("verdict", "Wrong. It went " + direction(went_up) + ".")
    draw_walk()


def direction(went_up):
    if went_up:
        return "up"
    return "down"


def guess_up(event):
    guess(True)


def guess_down(event):
    guess(False)


def walk_again(event):
    draw()


# ---------- 10: splits and size ----------
def reset_split():
    put("sh", 100)
    put("pr", 200.0)
    put("my", 5)


def split_page():
    reset_split()
    text = "<h2>Splits and size</h2>"
    text += "<p>A $5 share is not always cheaper than a $500 one. The price of one share depends on how many shares the company chose to cut itself into. A <b>stock split</b> cuts each share into more pieces.</p>"
    text += "<p>This company has 100 shares at $200 each, and you own 5.</p>"
    text += button("dosplit", "2-for-1 split") + button("undo", "Reset")
    text += "<div id='out'></div>"
    text += "<p><b>Which company is bigger?</b> Company A: $5 a share, 20 billion shares. Company B: $500 a share, 100 million shares. A is worth $100 billion. B is worth $50 billion. The $5 stock is the bigger company. Total value is called <b>market cap</b>: price x number of shares.</p>"
    text += mission("split", "Split until one share costs under $30.")
    return text


def update_split():
    shares = number_of("sh")
    price = float(get("pr"))
    mine = number_of("my")
    text = "<div class='stats'>" + stat(dollars(price), "one share") + stat(commas(shares), "shares total") + stat(str(mine), "you own") + "</div>"
    text += "<div class='stats two'>" + stat(dollars(shares * price), "company value") + stat(dollars(mine * price), "your stake") + "</div>"
    text += "<p class='note'>Each split makes more, cheaper shares. Nothing about the company's real value changes.</p>"
    show("out", text)
    if price < 30:
        win("split")


def do_split(event):
    if number_of("sh") < 1600:
        put("sh", number_of("sh") * 2)
        put("my", number_of("my") * 2)
        put("pr", float(get("pr")) / 2)
    update_split()


def undo_split(event):
    reset_split()
    update_split()


# ---------- 11: the market maker ----------
def spread_page():
    text = "<h2>The market maker</h2>"
    text += "<p>Who is on the other side of your trade? Often a <b>market maker</b>, a firm that always posts both a price to buy and a price to sell. It earns the small gap between them.</p>"
    text += "<p>You are the market maker. Each of 200 customers will trade with you only if your gap is small enough for them. Pick how many cents above and below the fair price you quote.</p>"
    text += slider("half", "Cents from fair price (each side)", 1, 10, 2)
    text += button("serve", "Open for 200 customers") + "<div id='out'></div>"
    text += more("Show the average results", spread_table())
    text += mission("spread", "Earn at least $5.50 in one session.")
    return text


def spread_table():
    text = "<span class='note'>Average earnings by setting, over many sessions:</span>"
    for half in range(1, 11):
        average = 200 * half * (11 - half) / 10
        text += "<div class='row'><span class='name'>" + str(half) + " cents</span>"
        text += "<span class='track'><span class='fill' style='width:" + str(round(average / 6)) + "%'></span></span>"
        text += "<span class='num'>" + dollars(average / 100) + "</span></div>"
    return text


def spread_changed(event):
    read("half")


def run_spread(event):
    half = read("half")
    trades = 0
    for customer in range(200):
        if random.randint(1, 10) >= half:
            trades += 1
    cents = trades * half
    text = "<p class='big'>" + str(trades) + " of 200 customers traded. You earned <b>" + dollars(cents / 100) + "</b>.</p>"
    if half < 4:
        text += "<p class='note'>Lots of trades, but each one earns very little.</p>"
    elif half > 7:
        text += "<p class='note'>Each trade earns a lot, but most customers walked away.</p>"
    else:
        text += "<p class='note'>A balance of volume and profit per trade.</p>"
    show("out", text)
    if cents >= 550:
        win("spread")


# ---------- 12: run the market ----------
def restart_market():
    put("price", 100.0)
    put("day", 0)
    put("fade", 0)
    put("used_e", 0)
    put("used_r", 0)
    put("used_u", 0)
    put("log1", "")
    put("log2", "")
    put("log3", "")
    flat(31, 100.0)


def market_page():
    restart_market()
    text = "<h2>Run the market</h2>"
    text += "<p>Everything you have learned now works together. Pick a news event for each day and watch the price react. You get 30 days.</p>"
    text += "<div id='out'></div>"
    text += "<div class='tags'>" + button("e_good", "Strong earnings") + button("e_bad", "Weak earnings") + button("r_cut", "Rate cut")
    text += button("r_hike", "Rate hike") + button("rumor", "Rumor spreads") + button("quiet", "Quiet day") + button("fresh", "Restart") + "</div>"
    text += "<p id='log' class='log'></p>"
    text += mission("market", "Use all three kinds of news: earnings, a rate change and a rumor.")
    return text


def draw_market():
    day = number_of("day")
    price = float(get("price"))
    text = chart(day + 1, 100)
    text += "<p class='big'>Day " + str(day) + " of 30: <b>" + dollars(price) + "</b> " + delta(100, price) + "</p>"
    show("out", text)
    show("log", get("log1") + get("log2") + get("log3"))
    if get("used_e") == "1" and get("used_r") == "1" and get("used_u") == "1":
        win("market")


def push(change, why, kind):
    day = number_of("day")
    if day >= 30:
        return
    price = float(get("price"))
    note = why
    if get("fade") == "1":
        change = change - 5
        note += " The old rumor fades too."
        put("fade", 0)
    change = change + random.randint(-1, 1)
    price = price * (1 + change / 100)
    day += 1
    put("day", day)
    put("price", price)
    put("h" + str(day), price)
    put("used_" + kind, 1)
    put("log3", get("log2"))
    put("log2", get("log1"))
    sign = "+"
    if change < 0:
        sign = ""
    put("log1", "Day " + str(day) + ": " + note + " " + sign + str(round(change, 1)) + "% to " + dollars(price) + "<br>")
    draw_market()


def event_good(event):
    push(8, "Earnings beat expectations.", "e")


def event_bad(event):
    push(-8, "Earnings fall short.", "e")


def event_cut(event):
    push(4, "Interest rates are cut, so future profits are worth more.", "r")


def event_hike(event):
    push(-4, "Interest rates rise, so future profits are worth less.", "r")


def event_rumor(event):
    put("fade", 1)
    push(10, "A rumor sends buyers rushing in.", "u")


def event_quiet(event):
    push(0, "Nothing happens.", "q")


def event_fresh(event):
    restart_market()
    draw_market()


# ---------- quizzes ----------
def myth_page():
    put("question", 1)
    put("score", 0)
    put("final", 0)
    return "<h2>Myth or fact</h2><div id='quiz'></div>" + mission("myth", "Get all 5.")


def quiz_page():
    put("question", 1)
    put("score", 0)
    put("final", 1)
    return "<h2>Final quiz</h2><div id='quiz'></div>" + mission("quiz", "Score 7 or more out of 8.")


def total_questions():
    if get("final") == "1":
        return 8
    return 5


def ask(prompt, first, second, third):
    put("answered", 0)
    text = "<p class='note'>Question " + get("question") + " of " + str(total_questions()) + "</p><p class='big'>" + prompt + "</p>"
    text += "<button class='item' id='a1' value='1'>" + first + "</button>"
    text += "<button class='item' id='a2' value='2'>" + second + "</button>"
    if third != "":
        text += "<button class='item' id='a3' value='3'>" + third + "</button>"
    show("quiz", text + "<div id='result'></div>")
    on("a1", "click", choose)
    on("a2", "click", choose)
    if third != "":
        on("a3", "click", choose)


def set_answer(number, why):
    put("right", number)
    put("reason", why)


def myth_question():
    question = number_of("question")
    if question == 1:
        ask("The company's CEO sets the price of its stock each morning.", "Myth", "Fact", "")
        set_answer(1, "The price comes from trades between buyers and sellers.")
    elif question == 2:
        ask("A stock's price can change even if nothing about the company changed.", "Myth", "Fact", "")
        set_answer(2, "A wave of buyers or sellers can move it, because the price is just the latest deal.")
    elif question == 3:
        ask("A $5 share is always a smaller company than a $500 share.", "Myth", "Fact", "")
        set_answer(1, "Market cap (price x shares) tells you size, not the price of one share.")
    elif question == 4:
        ask("When interest rates rise, future profits tend to be worth less today.", "Myth", "Fact", "")
        set_answer(2, "Later money counts for less when safe accounts pay more.")
    else:
        ask("If you study a stock's chart closely enough, you can reliably predict tomorrow's move.", "Myth", "Fact", "")
        set_answer(1, "Even professionals find it very hard. Short-term moves are mostly noise.")


def quiz_question():
    question = number_of("question")
    if question == 1:
        ask("What does a stock's price actually record?", "What the law says the company is worth", "The price of the most recent trade", "The CEO's decision")
        set_answer(2, "It is the price at which the last deal happened.")
    elif question == 2:
        ask("If many more people want to buy than sell, the price tends to...", "Fall", "Stay frozen", "Rise")
        set_answer(3, "Buyers compete with each other and bid up the price.")
    elif question == 3:
        ask("Why can a big buy order raise the price?", "It uses up the cheapest offers to sell", "Exchanges reward big orders", "Prices are set by the order's size alone")
        set_answer(1, "The next shares for sale cost more, so the last trade price climbs.")
    elif question == 4:
        ask("Profit rose, but less than analysts expected. The price will often...", "Fall", "Rise", "Freeze")
        set_answer(1, "A miss against expectations can outweigh growth.")
    elif question == 5:
        ask("Why do higher interest rates often push stock prices down?", "Companies stop making profits", "Future profits are worth less today", "Banks buy all the shares")
        set_answer(2, "Safe options pay more, so later profits look less valuable.")
    elif question == 6:
        ask("What does a 2-for-1 split do?", "Doubles your money", "Halves the company's value", "Doubles the shares and halves the price")
        set_answer(3, "Your total stake stays the same.")
    elif question == 7:
        ask("What is market cap?", "Price of one share x number of shares", "The highest price a share ever hit", "The profit per share")
        set_answer(1, "It is the total value the market puts on the company.")
    else:
        ask("How does a market maker earn money?", "From the gap between its buy and sell prices", "By guessing tomorrow's news", "By setting the price by decree")
        set_answer(1, "It buys a little lower and sells a little higher, many times.")


def next_question():
    final = get("final") == "1"
    score = number_of("score")
    if number_of("question") > total_questions():
        text = "<p class='big'>You scored " + str(score) + " out of " + str(total_questions()) + ".</p>" + button("again", "Try again")
        show("quiz", text)
        on("again", "click", retry)
        if final and score >= 7:
            win("quiz")
        if not final and score == 5:
            win("myth")
    elif final:
        quiz_question()
    else:
        myth_question()


def retry(event):
    put("question", 1)
    put("score", 0)
    next_question()


def choose(event):
    if get("answered") == "1":
        return
    put("answered", 1)
    choice = int(event.currentTarget.value)
    right = number_of("right")
    if choice == right:
        add("score", 1)
        event.currentTarget.class_name = "item yes"
        text = "<p class='good'>Correct! " + get("reason") + "</p>"
    else:
        event.currentTarget.class_name = "item no"
        document["a" + str(right)].class_name = "item yes"
        text = "<p class='bad'>Not quite. " + get("reason") + "</p>"
    show("result", text + button("onward", "Continue"))
    on("onward", "click", go_on)


def go_on(event):
    add("question", 1)
    next_question()


# ---------- the big picture ----------
def step_text(number):
    if number == 1:
        return "You decide a share is worth buying and place an <b>order</b>."
    elif number == 2:
        return "Your order joins the <b>order book</b>, the list of everyone's offers to buy and sell."
    elif number == 3:
        return "It meets a seller who agrees. That deal is a <b>trade</b>."
    elif number == 4:
        return "The trade's price becomes the <b>last price</b> that everyone sees."
    elif number == 5:
        return "News, interest rates and the mood of the crowd change what people think a share is worth, so they place <b>new offers</b>."
    return "The book shifts and the cycle repeats thousands of times a day. <b>The price is the result of all those deals.</b>"


def end_page():
    put("step", 1)
    text = "<h2>The big picture</h2><p>Follow one trade step by step.</p><div id='out'></div>" + button("walk", "Next step")
    text += "<p class='big'>Stars: " + get("stars") + " of " + str(STARS) + "</p>"
    if number_of("stars") == STARS:
        text += "<div class='lamp lit'>Every challenge complete.</div>"
    else:
        text += "<p class='note'>Open the menu to hunt for the ones you missed.</p>"
    text += "<p class='note'>Everything here is a simplified toy for learning. It is not investing advice.</p>"
    return text


def draw_steps():
    step = number_of("step")
    text = ""
    for number in range(1, step + 1):
        text += "<div class='step'><b>" + str(number) + "</b><span>" + step_text(number) + "</span></div>"
    show("out", text)
    document["walk"].disabled = step == 6


def next_step(event):
    if number_of("step") < 6:
        add("step", 1)
        draw_steps()


# ---------- page switching ----------
def draw():
    page = number_of("page")
    if page == 0:
        show("app", start_page())
        on("menu2", "click", menu_page)
    elif page == 1:
        show("app", share_page())
        on("own", "input", share_changed)
        on("cost", "input", share_changed)
        update_share()
    elif page == 2:
        show("app", deal_page())
        on("ask", "input", deal_changed)
        update_deal()
    elif page == 3:
        show("app", book_page())
        on("buy", "click", buy_now)
        on("sell", "click", sell_now)
        on("refill", "click", refill_book)
        on("size", "input", size_changed)
        render_book()
    elif page == 4:
        show("app", sd_page())
        on("buyers", "input", sd_changed)
        on("sellers", "input", sd_changed)
        on("run", "click", run_sd)
        update_sd()
    elif page == 5:
        show("app", news_page())
        on("expected", "input", news_changed)
        on("reported", "input", news_changed)
        update_news()
    elif page == 6:
        show("app", worth_page())
        on("profit", "input", worth_changed)
        on("grow", "input", worth_changed)
        update_worth()
    elif page == 7:
        show("app", rates_page())
        on("rate", "input", rates_changed)
        update_rates()
    elif page == 8:
        show("app", mood_page())
        on("copy", "input", mood_changed)
        on("go", "click", run_mood)
        mood_start()
    elif page == 9:
        show("app", walk_page())
        on("up", "click", guess_up)
        on("down", "click", guess_down)
        draw_walk()
    elif page == 10:
        show("app", split_page())
        on("dosplit", "click", do_split)
        on("undo", "click", undo_split)
        update_split()
    elif page == 11:
        show("app", spread_page())
        on("half", "input", spread_changed)
        on("serve", "click", run_spread)
    elif page == 12:
        show("app", market_page())
        on("e_good", "click", event_good)
        on("e_bad", "click", event_bad)
        on("r_cut", "click", event_cut)
        on("r_hike", "click", event_hike)
        on("rumor", "click", event_rumor)
        on("quiet", "click", event_quiet)
        on("fresh", "click", event_fresh)
        draw_market()
    elif page == 13:
        show("app", myth_page())
        next_question()
    elif page == 14:
        show("app", quiz_page())
        next_question()
    else:
        show("app", end_page())
        on("walk", "click", next_step)
        draw_steps()

    save("page", page)
    document["progress"].style.width = str(page / (LAST - 1) * 100) + "%"
    document["where"].text = "Stocks"
    document["back"].disabled = page == 0
    label = "Next"
    if page == 0:
        label = "Begin the tour"
    if page == LAST - 1:
        label = "Start over"
    document["next"].text = label
    show("fx", "")
    banner(page)
    document["scroll"].scrollTop = 0


def go_next(event):
    put("page", (number_of("page") + 1) % LAST)
    draw()


def go_back(event):
    if number_of("page") > 0:
        add("page", -1)
        draw()


on("next", "click", go_next)
load_stars()
count_stars()
put("page", int(load("page", "0")) % LAST)
on("back", "click", go_back)
on("menu", "click", menu_page)
draw()

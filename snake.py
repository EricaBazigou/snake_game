import turtle
import time
import random

# Ορισμός καθυστέρησης για την ταχύτητα του παιχνιδιού
delay = 0.1

# Σκορ
score = 0
high_score = 0

# --- 1. Ρύθμιση της Οθόνης (Screen Setup) ---
window = turtle.Screen()
window.title("Φιδάκι - Snake Game")
window.bgcolor("darkgreen")
window.setup(width=600, height=600)
# Απενεργοποιούμε τις αυτόματες ανανεώσεις της οθόνης για καλύτερη απόδοση
window.tracer(0) 

# --- 2. Κεφάλι του Φιδιού (Snake Head) ---
head = turtle.Turtle()
head.speed(0) # Η ταχύτητα κίνησης της χελώνας (όχι του παιχνιδιού)
head.shape("square")
head.color("white")
head.penup() # Δεν αφήνει ίχνος όταν κινείται
head.goto(0, 0)
head.direction = "stop"

# --- 3. Φαγητό (Food) ---
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

# --- 4. Λίστα Τμημάτων του Σώματος (Segments List) ---
segments = []

# --- 5. Πίνακας Σκορ (Scoreboard) ---
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle() # Κρύβουμε το σχήμα της χελώνας
pen.goto(0, 260)
pen.write("Score: 0  High Score: 0", align="center", font=("Courier", 24, "normal"))

# --- 6. Συναρτήσεις Κίνησης (Movement Functions) ---
def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        y = head.ycor() # Παίρνει την τρέχουσα y συντεταγμένη
        head.sety(y + 20) # Μετακινείται 20 pixels πάνω

    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)

    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)

    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

# --- 7. Επαναφορά Παιχνιδιού (Reset Game) ---
def reset_game():
    global score, high_score
    
    # Επαναφορά θέσης και κατεύθυνσης κεφαλιού
    head.goto(0, 0)
    head.direction = "stop"
    
    # Κρύψε τα τμήματα του σώματος
    for segment in segments:
        segment.goto(1000, 1000) # Τα στέλνουμε εκτός οθόνης
    
    # Καθάρισε τη λίστα
    segments.clear()
    
    # Επαναφορά σκορ
    if score > high_score:
        high_score = score
    score = 0
    pen.clear()
    pen.write(f"Score: {score}  High Score: {high_score}", align="center", font=("Courier", 24, "normal"))
    
    # Επαναφορά ταχύτητας
    global delay
    delay = 0.1

# --- 8. Δέσμευση Πλήκτρων (Keyboard Bindings) ---
window.listen() # Περιμένει για είσοδο από το πληκτρολόγιο
window.onkey(go_up, "Up")      # Βελάκι Πάνω
window.onkey(go_down, "Down")  # Βελάκι Κάτω
window.onkey(go_left, "Left")  # Βελάκι Αριστερά
window.onkey(go_right, "Right") # Βελάκι Δεξιά

# --- 9. Κύριος Βρόχος του Παιχνιδιού (Main Game Loop) ---
print("Ξεκίνησε ο βρόχος του παιχνιδιού...")
while True:
    window.update() # Ανανεώνει την οθόνη

    # A. Έλεγχος Συγκρούσεων με τα Σύνορα (Borders)
    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:
        time.sleep(1) # Σταματάει για 1 δευτερόλεπτο
        reset_game()

    # B. Έλεγχος Φαγητού (Food)
    if head.distance(food) < 20: # Αν το κεφάλι είναι κοντά στο φαγητό (20px)
        
        # 1. Μετακίνηση του φαγητού σε τυχαία θέση
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        food.goto(x, y)

        # 2. Προσθήκη νέου τμήματος στο σώμα
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("grey")
        new_segment.penup()
        segments.append(new_segment)
        
        # 3. Αύξηση σκορ και ταχύτητας
        score += 10
        delay -= 0.001 # Μικρή αύξηση ταχύτητας
        
        # 4. Ενημέρωση πίνακα σκορ
        pen.clear()
        pen.write(f"Score: {score}  High Score: {high_score}", align="center", font=("Courier", 24, "normal"))

    # C. Κίνηση των Τμημάτων του Σώματος (Moving Segments)
    # Μετακινεί το τελευταίο τμήμα στη θέση του προτελευταίου, κ.ο.κ.
    for index in range(len(segments) - 1, 0, -1):
        x = segments[index-1].xcor()
        y = segments[index-1].ycor()
        segments[index].goto(x, y)
    
    # Μετακινεί το τμήμα 0 στη θέση του κεφαλιού
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)

    # D. Κίνηση του Κεφαλιού (Moving Head)
    move()

    # E. Έλεγχος για Σύγκρουση με το Σώμα (Self-Collision)
    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(1)
            reset_game()

    # F. Καθυστέρηση (Delay)
    time.sleep(delay)

window.mainloop() # Κρατάει το παράθυρο ανοιχτό (αν και ο βρόχος while True το κάνει ήδη)
import os

from sqlalchemy import create_engine, delete
from sqlalchemy.orm import Session

from page_example.schema import Base, DBQuote

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///quotes.db")


SAMPLE_QUOTES = [
    (
        "Success is the sum of small efforts repeated day in and day out.",
        "Robert Collier",
    ),
    ("Do one thing every day that scares you.", "Eleanor Roosevelt"),
    ("The secret of getting ahead is getting started.", "Mark Twain"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    (
        "Discipline is choosing between what you want now and what you want most.",
        "Abraham Lincoln",
    ),
    (
        "You don't have to be great to start, but you have to start to be great.",
        "Zig Ziglar",
    ),
    ("Action is the foundational key to all success.", "Pablo Picasso"),
    ("Stay hungry, stay foolish.", "Steve Jobs"),
    ("The future depends on what you do today.", "Mahatma Gandhi"),
    ("If you can dream it, you can do it.", "Walt Disney"),
    ("A year from now you may wish you had started today.", "Karen Lamb"),
    ("Hard work beats talent when talent doesn't work hard.", "Tim Notke"),
    ("The best way out is always through.", "Robert Frost"),
    ("Done is better than perfect.", "Sheryl Sandberg"),
    ("You miss 100% of the shots you don't take.", "Wayne Gretzky"),
    ("Small progress is still progress.", "Unknown"),
    (
        "The only limit to our realization of tomorrow is our doubts of today.",
        "Franklin D. Roosevelt",
    ),
    ("Work hard in silence, let your success be your noise.", "Frank Ocean"),
    (
        "Success is not final, failure is not fatal: it is the courage to continue that counts.",
        "Winston Churchill",
    ),
    (
        "The man who moves a mountain begins by carrying away small stones.",
        "Confucius",
    ),
    ("Focus on being productive instead of busy.", "Tim Ferriss"),
    ("Don't watch the clock; do what it does. Keep going.", "Sam Levenson"),
    ("Start where you are. Use what you have. Do what you can.", "Arthur Ashe"),
    (
        "Great things are done by a series of small things brought together.",
        "Vincent Van Gogh",
    ),
    (
        "Your time is limited, so don't waste it living someone else's life.",
        "Steve Jobs",
    ),
    ("What you do today can improve all your tomorrows.", "Ralph Marston"),
    ("The only way to do great work is to love what you do.", "Steve Jobs"),
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
    (
        "Success usually comes to those who are too busy to be looking for it.",
        "Henry David Thoreau",
    ),
    (
        "The difference between ordinary and extraordinary is that little extra.",
        "Jimmy Johnson",
    ),
    (
        "Push yourself, because no one else is going to do it for you.",
        "Unknown",
    ),
    (
        "Motivation gets you going, but discipline keeps you growing.",
        "John C. Maxwell",
    ),
    ("Don't limit your challenges. Challenge your limits.", "Unknown"),
    ("Excellence is not an act, but a habit.", "Aristotle"),
    ("If opportunity doesn't knock, build a door.", "Milton Berle"),
    ("Success is where preparation and opportunity meet.", "Bobby Unser"),
    (
        "What we fear doing most is usually what we most need to do.",
        "Tim Ferriss",
    ),
    (
        "The harder you work for something, the greater you'll feel when you achieve it.",
        "Unknown",
    ),
    ("Make each day your masterpiece.", "John Wooden"),
    (
        "It's not whether you get knocked down, it's whether you get up.",
        "Vince Lombardi",
    ),
    ("Either you run the day or the day runs you.", "Jim Rohn"),
    (
        "Do what you can, with what you have, where you are.",
        "Theodore Roosevelt",
    ),
    ("The journey of a thousand miles begins with one step.", "Lao Tzu"),
    (
        "Perseverance is not a long race; it is many short races one after another.",
        "Walter Elliot",
    ),
    (
        "Success is liking yourself, liking what you do, and liking how you do it.",
        "Maya Angelou",
    ),
    (
        "Don't be afraid to give up the good to go for the great.",
        "John D. Rockefeller",
    ),
    ("It always seems impossible until it's done.", "Nelson Mandela"),
    ("Quality means doing it right when no one is looking.", "Henry Ford"),
    ("You are capable of more than you know.", "Glinda Banning"),
    (
        "Keep your eyes on the stars and your feet on the ground.",
        "Theodore Roosevelt",
    ),
]


def seed_quotes(database_url: str = DATABASE_URL) -> int:
    engine = create_engine(database_url)
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        session.execute(delete(DBQuote))
        session.add_all(
            [
                DBQuote(content=content, author=author)
                for content, author in SAMPLE_QUOTES
            ]
        )
        session.commit()

    return len(SAMPLE_QUOTES)


def main() -> None:
    inserted = seed_quotes()
    print(f"Seeded database with {inserted} sample quotes.")


if __name__ == "__main__":
    main()

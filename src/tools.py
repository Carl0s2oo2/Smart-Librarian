from typing import Optional

BOOK_SUMMARIES = {
    "I Am Malala": (
        "I Am Malala is the inspiring story of a young Pakistani girl who stood up for her right to an education in the face of grave danger. Malala refused to be silenced by Taliban rule, yet their brutal tactics seriously threatened her life. She miraculously survived and stands today to tell her story. A tale of true bravery, Malala refused to sit idle while girls were being devalued and maltreated in her valley. A shocking and yet inspiring story, Malala’s experiences will open your eyes to the lives of those not so fortunate. Many of us live charmed lives and forget that countless people are living in fear and persecution. I Am Malala gives you that timely reminder that perhaps you’re luckier than you think."
    ),
    "1984": (
        "1984 takes us into a dystopian society where the government has overreached and the world has been thrown into a totalitarian system of rule with mass surveillance and repressive regimentation of all persons and behaviors within the society. It showcases the dangers of letting the government-run unchecked and with all the power at its command. Mainly, the book centers on the effects of such a government on the population at large, mentally, and physically. Written by the amazing English novelist, journalist, and critic George Orwell, this book is a true literary masterpiece with thorough teachings applicable to the real world. ‘The best books... are those that tell you what you know already.’ ~ George Orwell, 1984."
    ),
    "One Up On Wall Street": (
        "Peter Lynch is a legendary value investor with one of the best investing track records—he managed the Magellan Fund at Fidelity Investment between 1977 and 1990, returning an average of 29.2% per year. His market expertise makes ‘One Up On Wall Street’ a monumental need for anyone interested in investing. Lynch argues that even the simplest people without any prior teaching can navigate the market and find hidden gems. He insists that the same skills he used to manage and win big in the market are the same he is teaching to readers worldwide. Key tips include warnings about stocks with high price-to-earnings ratios and caution for investors with little market knowledge. Contrary to popular belief, Lynch argues that the market is straightforward, and his method is purchasing stocks of undervalued firms awaiting profit."
    ),
    "To Kill a Mockingbird": (
        "A young girl in the American South witnesses racial injustice and moral growth through her father's defense of an innocent man."
    ),
    "Dune": (
        "On the desert planet Arrakis, a young noble becomes entangled in politics, prophecy, and the fight for control over the spice trade."
    ),
    "The Hobbit": (
        "Bilbo Baggins, a reluctant hobbit, joins a band of dwarves on a quest to reclaim their homeland from a fearsome dragon."
    ),
    "Sapiens: A Brief History of Humankind": (
        "An exploration of humanity’s evolution, from hunter-gatherers to the modern scientific age."
    ),
    "The Diary of a Young Girl": (
        "The writings of Anne Frank, a Jewish teenager hiding during WWII, capture her hopes and fears in confinement."
    ),
    "The Lean Startup": (
        "A guide to building startups through iterative product development, validated learning, and continuous innovation."
    ),
    "Meditations": (
        "Personal writings by the Roman emperor reflecting on Stoic philosophy, duty, and self-discipline."
    ),
    "The Girl with the Dragon Tattoo": (
        "A journalist and a hacker uncover dark secrets while investigating a wealthy family’s missing heir."
    ),
    "Pride and Prejudice": (
        "Elizabeth Bennet navigates love, family expectations, and class while clashing with the proud Mr. Darcy."
    ),
    "Atomic Habits": (
        "A framework for building good habits, breaking bad ones, and mastering small daily improvements."
    ),
}

def get_summary_by_title(title: str) -> Optional[str]:
    return BOOK_SUMMARIES.get(title)
# Survey Feedback Analyzer
# Step 1. Each index represents the same respondent across all four lists.
feedback_data = {
    'S_No': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Name': ['Ravi', 'Meera', 'Sam', 'Anu', 'Raj', 'Divya', 'Arjun', 'Kiran', 'Leela', 'Nisha'],
    'Feedback': [
        ' Very GOOD Service!!!',
        'poor support, not happy ',
        'GREAT experience! will come again.',
        'okay okay...',
        ' not BAD',
        'Excellent care, excellent staff!',
        'good food and good ambience!',
        'Poor response and poor handling of issue',
        'Satisfied. But could be better.',
        'Good support... quick service.'
    ],
    'Rating': [5, 2, 5, 3, 2, 5, 4, 1, 3, 4]
}


# Step 2. Collect additional responses.
def read_integer(prompt, minimum, maximum=None):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if value >= minimum and (maximum is None or value <= maximum):
            return value
        print("Please enter a number within the requested range.")


def add_feedbacks():
    count = read_integer("How many more feedbacks would you like to add (0 or more)? ", 0)
    for i in range(count):
        serial = feedback_data['S_No'][-1] + 1
        print(f"\nNew response {i + 1} of {count} (S_No {serial})")
        name = input("Name: ").strip()
        while not name:
            name = input("Please enter a name: ").strip()

        comment = input("Written feedback: ")
        while not clean_text(comment):
            comment = input("Please enter feedback containing text: ")

        rating = read_integer("Rating (1-5): ", 1, 5)
        feedback_data['S_No'].append(serial)
        feedback_data['Name'].append(name)
        feedback_data['Feedback'].append(comment)
        feedback_data['Rating'].append(rating)


# Step 3. Replace punctuation with spaces so adjacent words stay separate.
def clean_text(text):
    text = text.lower()
    for mark in ".,!?":
        text = text.replace(mark, " ")
    # split removes extra whitespace and join puts one space between words.
    return " ".join(text.split())


# Step 4. Count responses containing the whole word, even if repeated.
def count_word_in_feedbacks(word):
    word = clean_text(word)
    count = 0
    for comment in feedback_data['Feedback']:
        if word in clean_text(comment).split():
            count += 1
    return count


# Step 5. Summarize the cleaned responses.
def display_summary():
    print("\nCLEANED FEEDBACK DATA")
    print("{")
    for key, values in feedback_data.items():
        print(f"    {key!r}: {values},")
    print("}")

    ratings = feedback_data['Rating']
    comments = feedback_data['Feedback']
    print("\nTotal responses:", len(ratings))
    print(f"Average rating: {sum(ratings) / len(ratings):.2f} out of 5")

    # Display every comment tied for the highest word count.
    lengths = [len(comment.split()) for comment in comments]
    longest = max(lengths)
    print(f"\nLongest feedback ({longest} words):")
    for i in range(len(comments)):
        if lengths[i] == longest:
            print(feedback_data['Name'][i], "-", comments[i])

    unique_words = set()
    for comment in comments:
        unique_words.update(comment.split())
    print(f"\nUnique words ({len(unique_words)}):")
    print(sorted(unique_words))

    # Optional. zip keeps each person's details together while sorting.
    rows = zip(feedback_data['S_No'], feedback_data['Name'], comments, ratings)
    sorted_rows = sorted(rows, key=lambda row: row[3], reverse=True)
    print("\nFEEDBACK BY RATING (HIGHEST FIRST)")
    print("S_No | Name         | Rating | Feedback")
    for serial, name, comment, rating in sorted_rows:
        print(f"{serial:4} | {name:12} | {rating:6} | {comment}")


if __name__ == "__main__":
    print("SURVEY FEEDBACK ANALYZER")
    add_feedbacks()

    comments = feedback_data['Feedback']
    for i in range(len(comments)):
        comments[i] = clean_text(comments[i])

    print("\nRESPONSES CONTAINING EACH WORD")
    for word in ['good', 'poor', 'excellent']:
        print(f"{word}: {count_word_in_feedbacks(word)}")

    display_summary()

import sqlite3

DB_NAME = "kanban.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute('''CREATE TABLE IF NOT EXISTS boards (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT UNIQUE NOT NULL)''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS lists (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        board_id INTEGER,
                        name TEXT NOT NULL,
                        FOREIGN KEY(board_id) REFERENCES boards(id) ON DELETE CASCADE)''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS cards (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        list_id INTEGER,
                        title TEXT NOT NULL,
                        description TEXT,
                        FOREIGN KEY(list_id) REFERENCES lists(id) ON DELETE CASCADE)''')

    conn.commit()
    conn.close()


# ----------------- Helpers -----------------

def get_board_id(board_input):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    if board_input.isdigit():
        cur.execute("SELECT id FROM boards WHERE id = ?", (int(board_input),))
    else:
        cur.execute("SELECT id FROM boards WHERE LOWER(name) = LOWER(?)", (board_input,))
    row = cur.fetchone()
    conn.close()
    return row[0] if row else None


def get_list_id(list_input, board_id=None):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    if list_input.isdigit():
        cur.execute("SELECT id FROM lists WHERE id = ?", (int(list_input),))
    else:
        if board_id:
            cur.execute("SELECT id FROM lists WHERE LOWER(name) = LOWER(?) AND board_id = ?", (list_input, board_id))
        else:
            cur.execute("SELECT id FROM lists WHERE LOWER(name) = LOWER(?)", (list_input,))
    row = cur.fetchone()
    conn.close()
    return row[0] if row else None


def get_card_id(card_input, list_id=None):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    if card_input.isdigit():
        cur.execute("SELECT id FROM cards WHERE id = ?", (int(card_input),))
    else:
        if list_id:
            cur.execute("SELECT id FROM cards WHERE LOWER(title) = LOWER(?) AND list_id = ?", (card_input, list_id))
        else:
            cur.execute("SELECT id FROM cards WHERE LOWER(title) = LOWER(?)", (card_input,))
    row = cur.fetchone()
    conn.close()
    return row[0] if row else None


# ----------------- CRUD -----------------

def create_board(name):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT id FROM boards WHERE LOWER(name) = LOWER(?)", (name,))
    if cur.fetchone():
        print(f"Board '{name}' already exists.")
    else:
        cur.execute("INSERT INTO boards (name) VALUES (?)", (name,))
        conn.commit()
        print(f"Board '{name}' created.")
    conn.close()


def create_list(board_id, name):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("INSERT INTO lists (board_id, name) VALUES (?, ?)", (board_id, name))
    conn.commit()
    print(f"List '{name}' added to board {board_id}.")
    conn.close()


def create_card(list_id, title, description=""):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("INSERT INTO cards (list_id, title, description) VALUES (?, ?, ?)", 
                (list_id, title, description))
    conn.commit()
    print(f"Card '{title}' added.")
    conn.close()


def move_card(card_id, new_list_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("UPDATE cards SET list_id = ? WHERE id = ?", (new_list_id, card_id))
    conn.commit()
    print("Card moved successfully.")
    conn.close()


def show_board(board_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("SELECT name FROM boards WHERE id = ?", (board_id,))
    board = cur.fetchone()
    if not board:
        print("Board not found.")
        return

    print(f"\nBoard: {board[0]}")

    cur.execute("SELECT id, name FROM lists WHERE board_id = ?", (board_id,))
    lists = cur.fetchall()

    for lst in lists:
        print(f"\n  List: {lst[1]} (ID: {lst[0]})")
        cur.execute("SELECT id, title, description FROM cards WHERE list_id = ?", (lst[0],))
        cards = cur.fetchall()
        for card in cards:
            print(f"    Card {card[0]}: {card[1]} - {card[2]}")

    conn.close()


def show_all_boards():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM boards")
    boards = cur.fetchall()
    if not boards:
        print("No boards found.")
    else:
        print("\nAll Boards:")
        for b in boards:
            print(f"  ID: {b[0]}  Name: {b[1]}")
    conn.close()


def delete_card(card_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("DELETE FROM cards WHERE id = ?", (card_id,))
    conn.commit()
    print("Card deleted.")
    conn.close()


def delete_list(list_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("DELETE FROM cards WHERE list_id = ?", (list_id,))
    cur.execute("DELETE FROM lists WHERE id = ?", (list_id,))
    conn.commit()
    print("List and its cards deleted.")
    conn.close()


def delete_board(board_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    # Delete all cards in all lists of this board
    cur.execute("SELECT id FROM lists WHERE board_id = ?", (board_id,))
    lists = cur.fetchall()
    for lst in lists:
        cur.execute("DELETE FROM cards WHERE list_id = ?", (lst[0],))
    # Delete all lists
    cur.execute("DELETE FROM lists WHERE board_id = ?", (board_id,))
    # Delete the board
    cur.execute("DELETE FROM boards WHERE id = ?", (board_id,))
    conn.commit()
    print("Board and all its lists and cards deleted.")
    conn.close()


# ----------------- CLI -----------------

def print_menu():
    print("\nSimple Kanban CLI")
    print("1. Create board")
    print("2. Create list")
    print("3. Create card")
    print("4. Move card")
    print("5. Show board")
    print("6. Show all boards")
    print("7. Delete card")
    print("8. Delete list")
    print("9. Delete board")
    print("0. Exit")


if __name__ == "__main__":
    init_db()

    while True:
        print_menu()
        choice = input("\nEnter choice: ")

        if choice == "1":
            name = input("Board name: ")
            create_board(name)

        elif choice == "2":
            board_input = input("Board ID or Name: ")
            board_id = get_board_id(board_input)
            if not board_id:
                print("Board not found.")
                continue
            name = input("List name: ")
            create_list(board_id, name)

        elif choice == "3":
            list_input = input("List ID or Name: ")
            list_id = get_list_id(list_input)
            if not list_id:
                print("List not found.")
                continue
            title = input("Card title: ")
            desc = input("Description: ")
            create_card(list_id, title, desc)

        elif choice == "4":
            card_input = input("Card ID or Title: ")
            card_id = get_card_id(card_input)
            if not card_id:
                print("Card not found.")
                continue
            new_list_input = input("New List ID or Name: ")
            new_list_id = get_list_id(new_list_input)
            if not new_list_id:
                print("List not found.")
                continue
            move_card(card_id, new_list_id)

        elif choice == "5":
            board_input = input("Board ID or Name: ")
            board_id = get_board_id(board_input)
            if not board_id:
                print("Board not found.")
                continue
            show_board(board_id)

        elif choice == "6":
            show_all_boards()

        elif choice == "7":
            card_input = input("Card ID or Title: ")
            card_id = get_card_id(card_input)
            if not card_id:
                print("Card not found.")
                continue
            delete_card(card_id)

        elif choice == "8":
            list_input = input("List ID or Name: ")
            list_id = get_list_id(list_input)
            if not list_id:
                print("List not found.")
                continue
            delete_list(list_id)

        elif choice == "9":
            board_input = input("Board ID or Name: ")
            board_id = get_board_id(board_input)
            if not board_id:
                print("Board not found.")
                continue
            delete_board(board_id)

        elif choice == "0":
            break

        else:
            print("Invalid choice. Try again.")

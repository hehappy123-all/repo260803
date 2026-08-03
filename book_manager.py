import sys
from model.book import Book

book_list = []

# print_menu
def print_menu():
    print("----- menu -----")
    print("1. 도서 등록")
    print("2. 도서 목록조회")
    print("3. 도서 상세조회")
    print("4. 도서 삭제")
    print("0. 프로그램 종료")

# scan_user_input
def scan_user_input():
    return int(input("메뉴 선택 : "))

# process
def process(num):
    match num:
        case 0:
            print("프로그램을 종료합니다.")
            sys.exit(0)
        case 1:
            enroll_book()
        case 2:
            select_book_list()
        case 3:
            select_book_one()
        case 4:
            remove_book()

# 등록
def enroll_book():
    print("\n----- 도서 등록 -----")
    t = input("title : ")
    a = input("author : ")
    book = Book(title=t, author=a)
    book_list.append(book)
    print("도서 등록 완료.")

# 목록조회
def select_book_list():
    print("\n----- 도서 목록 조회 -----")
    if not book_list:
        print("등록된 도서가 없습니다.")
        return
    for idx, book in enumerate(book_list):
        print(f"{idx}. {book.title}")

# 상세조회
def select_book_one():
    print("\n----- 도서 상세 조회 -----")
    if not book_list:
        print("등록된 도서가 없습니다.")
        return
    num = int(input("도서 번호 : "))
    if 0 <= num < len(book_list):
        book = book_list[num]
        print(book)
    else:
        print("해당 번호의 도서가 존재하지 않습니다.")

# 삭제
def remove_book():
    print("\n----- 도서 삭제 -----")
    if not book_list:
        print("등록된 도서가 없습니다.")
        return
    num = int(input("삭제할 도서 : "))
    if 0 <= num < len(book_list):
        del book_list[num]
        print("도서 삭제 완료.")
    else:
        print("해당 번호의 도서가 존재하지 않습니다.")
def show_todos(todos):
    """할 일 목록을 화면에 출력한다."""
    if not todos:
        print("등록된 할 일이 없습니다.")
        return

    print("\n[할 일 목록]")
    for index, todo in enumerate(todos, start=1):
        status = "완료" if todo["completed"] else "미완료"
        print(f"{index}. [{status}] {todo['title']}")


def search_todos(todos, keyword):
    """제목에 검색어가 들어간 할 일만 골라서 새 리스트로 반환한다."""
    # 대소문자 차이를 무시하려고 둘 다 소문자로 바꿔서 비교한다.
    keyword = keyword.lower()
    return [todo for todo in todos if keyword in todo["title"].lower()]


def choose_todo_index(todos, action):
    """사용자가 선택한 할 일의 번호를 반환한다."""
    if not todos:
        print("등록된 할 일이 없습니다.")
        return None

    show_todos(todos)
    try:
        index = int(input(f"{action}할 번호를 입력하세요: "))
    except ValueError:
        print("숫자를 입력해 주세요.")
        return None

    if index < 1 or index > len(todos):
        print("올바른 번호를 입력해 주세요.")
        return None

    return index - 1


def main():
    todos = []

    while True:
        print(
            "\n1. 목록 보기  2. 추가  3. 완료  4. 삭제  5. 종료  6. 검색"
        )
        choice = input("메뉴를 선택하세요: ").strip()

        if choice == "1":
            show_todos(todos)
        elif choice == "2":
            title = input("할 일 제목을 입력하세요: ").strip()
            if title:
                todos.append({"title": title, "completed": False})
                print("할 일이 추가되었습니다.")
            else:
                print("제목을 입력해 주세요.")
        elif choice == "3":
            index = choose_todo_index(todos, "완료")
            if index is not None:
                todos[index]["completed"] = True
                print("할 일을 완료 처리했습니다.")
        elif choice == "4":
            index = choose_todo_index(todos, "삭제")
            if index is not None:
                deleted = todos.pop(index)
                print(f"'{deleted['title']}' 할 일을 삭제했습니다.")
        elif choice == "5":
            print("프로그램을 종료합니다.")
            break
        elif choice == "6":
            keyword = input("검색어를 입력하세요: ").strip()
            if not keyword:
                print("검색어를 입력해 주세요.")
            else:
                # 검색 결과만 골라서 같은 형식으로 출력한다.
                results = search_todos(todos, keyword)
                if results:
                    print(f"\n'{keyword}' 검색 결과")
                    show_todos(results)
                else:
                    print(f"'{keyword}'가 제목에 들어간 할 일이 없습니다.")
        else:
            print("1부터 6까지의 메뉴 번호를 입력해 주세요.")


if __name__ == "__main__":
    main()

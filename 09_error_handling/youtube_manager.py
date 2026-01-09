import json

file_name = "youtube.txt"


def load_data():
    try:
        with open(file_name, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_data_helper(videos):
    with open(file_name, "w") as file:
        json.dump(videos, file)


def list_all_videos(videos):
    print("\n")
    print("*" * 50)
    for index, video in enumerate(videos, start=1):
        print(f"{index}. {video['name']}, Duration: {video['time']} ")
    print("\n")
    print("*" * 50)


def add_videos(videos):
    name = input("Enter Video Name: ")
    time = input("Enter Video Time: ")
    videos.append({"name": name, "time": time})
    save_data_helper(videos)


def update_videos(videos):
    list_all_videos(videos)
    index = int(input("Enter the video number to update: "))
    if 1 <= index <= len(videos):
        name = input("Enter the new video name ")
        time = input("Enter the new video time ")
        videos[index - 1] = {"name": name, "time": time}
        save_data_helper(videos)
    else:
        print("Invalid Video Index Selected")


def delete_videos(videos):
    list_all_videos(videos)
    index = int(input("Enter the Video Number to be Deleted: "))

    if 1 <= index <= len(videos):
        del videos[index-1]
        save_data_helper(videos)
    else:
        print("Invalid Video Index Selected")


def main():
    videos = load_data()
    while True:
        print("\n Youtube Manager | Choose an option")
        print("1. List all Youtube Videos ")
        print("2. Add a Youtube Video ")
        print("3. Update a Youtube Video Details ")
        print("4. Delete a Youtube Video ")
        print("5. Exit the App ")
        choice = input("Enter your choice: ")
        # print(videos)

        match choice:
            case "1":
                list_all_videos(videos)
            case "2":
                add_videos(videos)
            case "3":
                update_videos(videos)
            case "4":
                delete_videos(videos)
            case "5":
                break
            case _:
                print("Invalid Choice")


if __name__ == "__main__":
    main()

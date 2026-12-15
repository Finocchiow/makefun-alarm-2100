import os

LINE = "5:00. I texted your boss 'on my way' and your coffee maker 'they're up.' One of us is lying, and it is not me."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()

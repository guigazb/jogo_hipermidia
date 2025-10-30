import GameController

def main():
    file_path = 'data.json'
    controller = GameController.GameController(file_path)
    controller.run()

if __name__ == "__main__":
    main()
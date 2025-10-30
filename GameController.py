import GameView
import GameModel

class GameController:
    def __init__(self, file_path):
        self.model = GameModel.GameModel(file_path)
        self.view = GameView.GameView()
        self.view.max_items = self.model.max_items  # Para exibir no inventário

    def parse_command(self, input_text):
        """Parseia o comando do usuário"""
        words = input_text.split()
        if not words:
            return None
        
        command = words[0]
        args = words[1:]
        
        return {
            'command': command,
            'args': ' '.join(args) if args else ''
        }

    def handle_move(self, direction):
        if self.model.move_to(direction):
            return True
        return False

    def handle_pick(self, item):
        if self.model.pick_item(item):
            self.view.show_pick_success(item)
            return True
        elif len(self.model.inventory) >= self.model.max_items:
            self.view.show_pick_full_inventory()
        else:
            self.view.show_pick_fail()
        return False

    def handle_use(self, item):
        result = self.model.use_item(item)
        if result:
            self.view.show_use_success(result)
            return True
        self.view.show_use_fail()
        return False

    def run(self):
        self.view.show_welcome()
        
        while True:
            # Mostra estado atual do jogo
            self.view.show_position(
                self.model.get_current_position(),
                self.model.get_description()
            )
            
            self.view.show_directions(self.model.get_valid_directions())
            self.view.show_available_items(self.model.get_available_items())
            self.view.show_inventory(self.model.get_inventory())
            self.view.show_menu()

            # Processa input do usuário
            user_input = self.view.get_user_input()
            parsed = self.parse_command(user_input)

            if not parsed:
                continue

            command, args = parsed['command'], parsed['args']

            if command == "sair":
                self.view.show_game_over()
                break
            elif command == "ir" and args:
                self.handle_move(args)
            elif command == "pegar" and args:
                self.handle_pick(args)
            elif command == "usar" and args:
                self.handle_use(args)
            elif command == "inventario":
                self.view.show_inventory(self.model.get_inventory())
            else:
                self.view.show_invalid_command()
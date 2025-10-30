import json

class GameModel:
    def __init__(self, file_path):
        self.file_path = file_path
        self.data = self._load_json()
        self.current_position = self.data.get("main", "hall")
        self.inventory = []
        self.max_items = self.data.get("max_itens", 2)

    def _load_json(self):
        with open(self.file_path, 'r') as file:
            return json.load(file)

    def get_current_position(self):
        return self.current_position

    def get_description(self):
        return self.data.get(self.current_position, {}).get("description", "Local desconhecido")

    def get_valid_directions(self):
        return list(self.data.get(self.current_position, {}).get("directions", {}).keys())

    def move_to(self, direction):
        directions = self.data.get(self.current_position, {}).get("directions", {})
        if direction in directions:
            self.current_position = directions[direction]
            return True
        return False

    def get_items_in_location(self):
        return self.data.get(self.current_position, {}).get("itens", {})

    def get_available_items(self):
        """Retorna itens disponíveis na localização atual"""
        location_items = self.get_items_in_location()
        return {item: desc for item, desc in location_items.items() 
                if item not in self.inventory}

    def can_pick_item(self, item):
        return (item in self.get_available_items() and 
                len(self.inventory) < self.max_items)

    def pick_item(self, item):
        if self.can_pick_item(item):
            self.inventory.append(item)
            return True
        return False

    def has_item(self, item):
        return item in self.inventory

    def use_item(self, item):
        """Processa o uso de um item na localização atual"""
        use_actions = self.data.get(self.current_position, {}).get("use", [])
        for action in use_actions:
            if action.get("item") == item and self.has_item(item):
                return action.get("description", "Nada aconteceu.")
        return None

    def get_inventory(self):
        return self.inventory.copy()
class GameView:
    def show_welcome(self):
        print("\n" + "="*50)
        print("🎮 BEM-VINDO AO JOGO DE AVENTURA!")
        print("="*50 + "\n")

    def show_position(self, position, description):
        print(f"\n🏠 Você está no: {position}")
        print(f"📝 {description}")

    def show_directions(self, directions):
        if directions:
            print(f"🧭 Saídas disponíveis: {', '.join(directions)}")
        else:
            print("🧭 Não há saídas disponíveis.")

    def show_available_items(self, items):
        if items:
            print("🎒 Itens disponíveis aqui:")
            for item, desc in items.items():
                print(f"   • {item} ({desc})")
        else:
            print("🎒 Não há itens disponíveis aqui.")

    def show_inventory(self, inventory):
        if inventory:
            print(f"🔍 Seu inventário ({len(inventory)}/{self.max_items}): {', '.join(inventory)}")
        else:
            print("🔍 Seu inventário está vazio.")

    def show_menu(self):
        print("\n" + "-"*30)
        print("Comandos disponíveis:")
        print("  ir [direção]  - Mover")
        print("  pegar [item]  - Coletar item")
        print("  usar [item]   - Usar item")
        print("  inventario    - Ver inventário")
        print("  sair          - Sair do jogo")
        print("-"*30)

    def get_user_input(self):
        return input("\n> ").strip().lower()

    def show_invalid_command(self):
        print("❌ Comando inválido! Digite 'inventario' para ajuda.")

    def show_pick_success(self, item):
        print(f"✅ {item} coletado com sucesso!")

    def show_pick_full_inventory(self):
        print("❌ Inventário cheio! (Máximo 2 itens)")

    def show_pick_fail(self):
        print("❌ Item não disponível aqui.")

    def show_use_success(self, message):
        print(f"✨ {message}")

    def show_use_fail(self):
        print("❌ Item não pode ser usado aqui ou você não o possui.")

    def show_game_over(self):
        print("\n🎉 OBRIGADO POR JOGAR!")
        print("👋 Até a próxima!")
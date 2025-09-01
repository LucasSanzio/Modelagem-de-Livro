class Livro:
    def __init__(self, titulo:str, autor:str, ano_publicacao:str, disponivel:bool=True):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.disponivel = disponivel

    def exibir_detalhes(self):
        status = "Disponível" if self.disponivel else "Emprestado"
        print("\n--- Detalhes do Livro ---")
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Ano de Publicação: {self.ano_publicacao}")
        print(f"Status: {status}")
        print("-------------------------")

    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            print(f"O livro \"{self.titulo}\" foi emprestado com sucesso.")
        else:
            print(f"O livro \"{self.titulo}\" já está emprestado.")

    def devolver(self):
        if not self.disponivel:
            self.disponivel = True
            print(f"O livro \"{self.titulo}\" foi devolvido com sucesso.")
        else:
            print(f"O livro \"{self.titulo}\" já está disponível.")


# Testes
livro1 = Livro("O Senhor dos Anéis", "J.R.R. Tolkien", "1954")
livro2 = Livro("1984", "George Orwell", "1949", False)

livro1.exibir_detalhes()
livro1.emprestar()
livro1.exibir_detalhes()
livro1.emprestar()  # Tentativa de emprestar novamente

livro2.exibir_detalhes()
livro2.devolver()
livro2.exibir_detalhes()
livro2.devolver()  # Tentativa de devolver novamente

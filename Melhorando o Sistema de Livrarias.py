import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Dict, Any
import random

class BookstoreSystem:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Sistema de Livraria - Catálogo Digital")
        self.root.geometry("1000x1000")
        
        # Lista para armazenar os livros
        self.books: List[Dict[str, Any]] = []
        
        # Gêneros pré-definidos
        self.genres = [
            "Ficção", "Romance", "Fantasia", "Ficção Científica", 
            "Mistério", "Suspense", "Terror", "Aventura",
            "Biografia", "História", "Ciência", "Autoajuda",
            "Infantil", "Juvenil", "Poesia", "Teatro", "Outro"
        ]
        
        # Criar a interface
        self.create_widgets()
        
    def create_widgets(self):
        """Cria todos os widgets da interface"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Frame de entrada de dados
        input_frame = ttk.LabelFrame(main_frame, text="Adicionar Novo Livro", padding="10")
        input_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Campos de entrada - Título
        ttk.Label(input_frame, text="Título:*").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.title_entry = ttk.Entry(input_frame, width=30)
        self.title_entry.grid(row=0, column=1, sticky=tk.W)
        
        # Campos de entrada - Autor
        ttk.Label(input_frame, text="Autor:*").grid(row=1, column=0, sticky=tk.W, padx=(0, 5))
        self.author_entry = ttk.Entry(input_frame, width=30)
        self.author_entry.grid(row=1, column=1, sticky=tk.W)
        
        # Campos de entrada - Ano
        ttk.Label(input_frame, text="Ano:*").grid(row=2, column=0, sticky=tk.W, padx=(0, 5))
        self.year_entry = ttk.Entry(input_frame, width=30)
        self.year_entry.grid(row=2, column=1, sticky=tk.W)
        
        # Campo de entrada - Gênero
        ttk.Label(input_frame, text="Gênero:*").grid(row=3, column=0, sticky=tk.W, padx=(0, 5))
        self.genre_combo = ttk.Combobox(input_frame, values=self.genres, width=27, state="readonly")
        self.genre_combo.grid(row=3, column=1, sticky=tk.W)
        self.genre_combo.set("Selecione um gênero")
        
        # Botão Adicionar Livro
        self.add_button = ttk.Button(input_frame, text="Adicionar Livro", command=self.add_book)
        self.add_button.grid(row=4, column=0, columnspan=2, pady=10)
        
        # Frame de informações
        info_frame = ttk.Frame(main_frame)
        info_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Contador de livros
        self.book_count_label = ttk.Label(info_frame, text="Total de Livros: 0", font=('Arial', 10, 'bold'))
        self.book_count_label.pack(side=tk.LEFT)
        
        # Mensagem de feedback
        self.feedback_label = ttk.Label(info_frame, text="", foreground="green")
        self.feedback_label.pack(side=tk.RIGHT)
        
        # Frame de pesquisa
        search_frame = ttk.LabelFrame(main_frame, text="Pesquisar Livros", padding="10")
        search_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(search_frame, text="Pesquisar:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.search_entry = ttk.Entry(search_frame, width=30)
        self.search_entry.grid(row=0, column=1, sticky=tk.W)
        
        self.search_button = ttk.Button(search_frame, text="Pesquisar", command=self.search_books)
        self.search_button.grid(row=0, column=2, padx=(10, 0))
        
        # Botão para limpar pesquisa
        self.clear_search_button = ttk.Button(search_frame, text="Mostrar Todos", command=self.show_all_books)
        self.clear_search_button.grid(row=0, column=3, padx=(10, 0))
        
        # Botão livro aleatório
        self.random_book_button = ttk.Button(search_frame, text="Livro Aleatório", command=self.show_random_book)
        self.random_book_button.grid(row=0, column=4, padx=(10, 0))
        
        # Frame de controles
        controls_frame = ttk.Frame(main_frame)
        controls_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Botões de ordenação
        ttk.Button(controls_frame, text="Ordenar por Título", 
                  command=lambda: self.sort_books('title')).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(controls_frame, text="Ordenar por Autor", 
                  command=lambda: self.sort_books('author')).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(controls_frame, text="Ordenar por Ano", 
                  command=lambda: self.sort_books('year')).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(controls_frame, text="Ordenar por Gênero", 
                  command=lambda: self.sort_books('genre')).pack(side=tk.LEFT, padx=(0, 10))
        
        # Botão Remover
        self.remove_button = ttk.Button(controls_frame, text="Remover Livro Selecionado", 
                                       command=self.remove_book)
        self.remove_button.pack(side=tk.RIGHT)
        
        # Treeview para exibir os livros
        tree_frame = ttk.Frame(main_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        # Criar a treeview com scrollbar
        self.tree = ttk.Treeview(tree_frame, columns=('Título', 'Autor', 'Ano', 'Gênero'), show='headings')
        
        # Definir headings
        self.tree.heading('Título', text='Título')
        self.tree.heading('Autor', text='Autor')
        self.tree.heading('Ano', text='Ano')
        self.tree.heading('Gênero', text='Gênero')
        
        # Definir largura das colunas
        self.tree.column('Título', width=250)
        self.tree.column('Autor', width=200)
        self.tree.column('Ano', width=80)
        self.tree.column('Gênero', width=150)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Bind duplo clique para edição rápida
        self.tree.bind('<Double-1>', self.on_double_click)
        
        # Bind Enter key para adicionar livro
        self.root.bind('<Return>', lambda event: self.add_book())
        
    def validate_title(self, title: str) -> bool:
        """Valida o título do livro"""
        title = title.strip()
        if not title:
            self.show_feedback("O título não pode estar vazio!", "red")
            return False
        if len(title) < 2:
            self.show_feedback("O título deve ter pelo menos 2 caracteres!", "red")
            return False
        return True
    
    def validate_author(self, author: str) -> bool:
        """Valida o autor do livro"""
        author = author.strip()
        if not author:
            self.show_feedback("O autor não pode estar vazio!", "red")
            return False
        if len(author) < 2:
            self.show_feedback("O autor deve ter pelo menos 2 caracteres!", "red")
            return False
        return True
    
    def validate_year(self, year: str) -> bool:
        """Valida o ano de publicação"""
        try:
            year_int = int(year)
            current_year = 2024  # Ano atual
            if year_int < 1000 or year_int > current_year:
                self.show_feedback(f"Por favor, insira um ano válido (1000-{current_year})!", "red")
                return False
            return True
        except ValueError:
            self.show_feedback("O ano deve ser um número válido!", "red")
            return False
    
    def validate_genre(self, genre: str) -> bool:
        """Valida o gênero do livro"""
        if not genre or genre == "Selecione um gênero":
            self.show_feedback("Por favor, selecione um gênero!", "red")
            return False
        return True
    
    def show_feedback(self, message: str, color: str = "green"):
        """Exibe mensagem de feedback visual"""
        self.feedback_label.config(text=message, foreground=color)
        # Limpar mensagem após 3 segundos
        self.root.after(3000, lambda: self.feedback_label.config(text=""))
    
    def update_book_count(self):
        """Atualiza o contador de livros"""
        count = len(self.books)
        self.book_count_label.config(text=f"Total de Livros: {count}")
    
    def add_book(self):
        """Adiciona um livro à lista"""
        title = self.title_entry.get().strip()
        author = self.author_entry.get().strip()
        year = self.year_entry.get().strip()
        genre = self.genre_combo.get()
        
        # Validações
        if not all([
            self.validate_title(title),
            self.validate_author(author),
            self.validate_year(year),
            self.validate_genre(genre)
        ]):
            return
        
        # Adicionar livro à lista
        book = {
            'title': title,
            'author': author,
            'year': int(year),
            'genre': genre
        }
        self.books.append(book)
        
        # Atualizar treeview
        self.update_treeview()
        
        # Atualizar contador
        self.update_book_count()
        
        # Feedback de sucesso
        self.show_feedback(f"Livro '{title}' adicionado com sucesso!", "green")
        
        # Limpar campos de entrada
        self.title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.year_entry.delete(0, tk.END)
        self.genre_combo.set("Selecione um gênero")
        
        # Focar no campo título
        self.title_entry.focus()
        
    def search_books(self):
        """Pesquisa livros usando busca linear e destaca resultados"""
        search_term = self.search_entry.get().strip().lower()
        
        if not search_term:
            self.show_all_books()
            return
        
        # Busca linear nos livros
        results = []
        for book in self.books:
            if (search_term in book['title'].lower() or 
                search_term in book['author'].lower() or
                search_term in str(book['year']) or
                search_term in book['genre'].lower()):
                results.append(book)
        
        # Atualizar treeview com resultados
        self.update_treeview(results)
        
        # Destacar resultados na pesquisa
        self.highlight_search_results(search_term)
        
        # Feedback
        if results:
            self.show_feedback(f"Encontrados {len(results)} livro(s) para '{search_term}'", "blue")
        else:
            self.show_feedback(f"Nenhum livro encontrado para '{search_term}'", "orange")
        
    def highlight_search_results(self, search_term: str):
        """Destaca os resultados da pesquisa na treeview"""
        for item in self.tree.get_children():
            values = [str(v).lower() for v in self.tree.item(item)['values']]
            if any(search_term in value for value in values):
                self.tree.tag_configure('highlight', background='lightyellow')
                self.tree.item(item, tags=('highlight',))
            else:
                self.tree.item(item, tags=())
        
    def show_all_books(self):
        """Mostra todos os livros"""
        self.search_entry.delete(0, tk.END)
        self.update_treeview()
        self.show_feedback("Mostrando todos os livros", "green")
        
    def show_random_book(self):
        """Exibe um livro aleatório do catálogo"""
        if not self.books:
            self.show_feedback("Nenhum livro no catálogo para selecionar!", "orange")
            return
        
        random_book = random.choice(self.books)
        
        # Limpar seleção anterior
        for item in self.tree.selection():
            self.tree.selection_remove(item)
        
        # Encontrar e selecionar o livro aleatório na treeview
        for item in self.tree.get_children():
            values = self.tree.item(item)['values']
            if (values[0] == random_book['title'] and 
                values[1] == random_book['author'] and 
                values[2] == random_book['year']):
                self.tree.selection_add(item)
                self.tree.focus(item)
                self.tree.see(item)
                break
        
        # Feedback
        self.show_feedback(f"Livro aleatório: '{random_book['title']}' por {random_book['author']}", "purple")
        
    def sort_books(self, key: str):
        """Ordena os livros por título, autor, ano ou gênero"""
        if key == 'year':
            self.books.sort(key=lambda x: x[key])
        else:
            self.books.sort(key=lambda x: x[key].lower())
        
        self.update_treeview()
        self.show_feedback(f"Livros ordenados por {key}", "green")
        
    def remove_book(self):
        """Remove o livro selecionado"""
        selected_item = self.tree.selection()
        
        if not selected_item:
            self.show_feedback("Por favor, selecione um livro para remover!", "orange")
            return
        
        # Confirmar remoção
        item = self.tree.item(selected_item[0])
        book_title = item['values'][0]
        
        if messagebox.askyesno("Confirmar Remoção", f"Tem certeza que deseja remover o livro '{book_title}'?"):
            # Encontrar índice do livro
            index = -1
            for i, book in enumerate(self.books):
                if (book['title'] == item['values'][0] and 
                    book['author'] == item['values'][1] and 
                    book['year'] == int(item['values'][2])):
                    index = i
                    break
            
            if index != -1:
                # Remover da lista
                removed_book = self.books.pop(index)
                
                # Atualizar treeview
                self.update_treeview()
                
                # Atualizar contador
                self.update_book_count()
                
                # Feedback
                self.show_feedback(f"Livro '{removed_book['title']}' removido com sucesso!", "green")
                
    def on_double_click(self, event):
        """Edita o livro selecionado com duplo clique"""
        selected_item = self.tree.selection()
        if selected_item:
            item = self.tree.item(selected_item[0])
            values = item['values']
            
            # Preencher campos de entrada com dados do livro selecionado
            self.title_entry.delete(0, tk.END)
            self.title_entry.insert(0, values[0])
            
            self.author_entry.delete(0, tk.END)
            self.author_entry.insert(0, values[1])
            
            self.year_entry.delete(0, tk.END)
            self.year_entry.insert(0, values[2])
            
            self.genre_combo.set(values[3])
            
            # Remover o livro antigo
            self.remove_book()
            
    def update_treeview(self, books_list=None):
        """Atualiza a treeview com a lista de livros"""
        # Limpar treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Usar lista fornecida ou lista completa
        display_books = books_list if books_list is not None else self.books
        
        # Adicionar livros à treeview
        for book in display_books:
            self.tree.insert('', tk.END, values=(
                book['title'], 
                book['author'], 
                book['year'],
                book['genre']
            ))
    
    def run(self):
        """Executa a aplicação"""
        self.root.mainloop()

# Criar e executar a aplicação
if __name__ == "__main__":
    app = BookstoreSystem()
    app.run()
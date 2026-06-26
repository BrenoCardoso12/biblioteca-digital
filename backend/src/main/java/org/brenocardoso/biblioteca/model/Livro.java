package org.brenocardoso.biblioteca.model;

import jakarta.persistence.*;

@Entity
@Table(name = "livros")
public class Livro {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false)
    private String titulo;

    @Column(nullable = false)
    private String autor;

    private Integer ano;
    private String categoria;

    @Column(nullable = false)
    private boolean disponivel = true;

    public Livro() {}

    public Livro(String titulo, String autor, Integer ano, String categoria, boolean disponivel) {
        this.titulo = titulo;
        this.autor = autor;
        this.ano = ano;
        this.categoria = categoria;
        this.disponivel = disponivel;
    }

    public void emprestar() {
        if (!disponivel) throw new IllegalStateException("Livro ja esta emprestado.");
        this.disponivel = false;
    }

    public void devolver() {
        if (disponivel) throw new IllegalStateException("Livro nao estava emprestado.");
        this.disponivel = true;
    }

    public void exibir_dados() {
        System.out.printf("[%d] %s - %s (%d) | %s | %s%n", id, titulo, autor, ano, categoria, disponivel ? "Disponivel" : "Emprestado");
    }

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    public String getTitulo() { return titulo; }
    public void setTitulo(String titulo) { this.titulo = titulo; }
    public String getAutor() { return autor; }
    public void setAutor(String autor) { this.autor = autor; }
    public Integer getAno() { return ano; }
    public void setAno(Integer ano) { this.ano = ano; }
    public String getCategoria() { return categoria; }
    public void setCategoria(String categoria) { this.categoria = categoria; }
    public boolean isDisponivel() { return disponivel; }
    public void setDisponivel(boolean disponivel) { this.disponivel = disponivel; }
}

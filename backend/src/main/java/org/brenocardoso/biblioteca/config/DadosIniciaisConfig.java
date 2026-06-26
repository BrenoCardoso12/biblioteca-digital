package org.brenocardoso.biblioteca.config;

import org.brenocardoso.biblioteca.model.Livro;
import org.brenocardoso.biblioteca.repository.LivroRepository;
import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import java.util.List;

@Configuration
public class DadosIniciaisConfig {

    @Bean
    public CommandLineRunner popularAcervo(LivroRepository repo) {
        return args -> {
            if (repo.count() > 0) return;
            List<Livro> acervo = List.of(
                new Livro("Biblia NVI",                       "Sociedade Biblica Internacional", 2001, "Religiao",    false),
                new Livro("Cocorico, e chule, ne?",           "Estudio Alphaville",              2005, "Infantil",    false),
                new Livro("Dom Casmurro",                     "Machado de Assis",                1899, "Literatura",  false),
                new Livro("O Pequeno Principe",               "Antoine de Saint-Exupery",        1943, "Classico",    true),
                new Livro("1984",                             "George Orwell",                   1949, "Distopia",    true),
                new Livro("Harry Potter e a Pedra Filosofal", "J.K. Rowling",                    1997, "Fantasia",    true),
                new Livro("Sapiens",                          "Yuval Noah Harari",               2011, "Nao-ficcao",  true),
                new Livro("O Alquimista",                     "Paulo Coelho",                    1988, "Ficcao",      true),
                new Livro("A Revolucao dos Bichos",           "George Orwell",                   1945, "Distopia",    true),
                new Livro("Codigo Limpo",                     "Robert C. Martin",                2008, "Programacao", true)
            );
            repo.saveAll(acervo);
        };
    }
}

package org.brenocardoso.biblioteca.service.funcional;

import org.brenocardoso.biblioteca.dto.EstatisticasDTO;
import org.brenocardoso.biblioteca.model.Livro;
import java.util.List;
import java.util.stream.Collectors;

public class BibliotecaFuncional {

    public static List<Livro> livros_disponiveis(List<Livro> acervo) {
        return acervo.stream().filter(Livro::isDisponivel).collect(Collectors.toList());
    }

    public static List<Livro> livros_emprestados(List<Livro> acervo) {
        return acervo.stream().filter(l -> !l.isDisponivel()).collect(Collectors.toList());
    }

    public static List<String> apenas_titulos(List<Livro> acervo) {
        return acervo.stream().map(Livro::getTitulo).collect(Collectors.toList());
    }

    public static EstatisticasDTO calcular_estatisticas(List<Livro> acervo) {
        long total = acervo.stream().count();
        long disponiveis = acervo.stream().filter(Livro::isDisponivel).count();
        long emprestados = acervo.stream().filter(l -> !l.isDisponivel()).count();
        return new EstatisticasDTO(total, disponiveis, emprestados, apenas_titulos(acervo));
    }
}

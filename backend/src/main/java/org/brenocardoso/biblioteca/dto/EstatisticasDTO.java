package org.brenocardoso.biblioteca.dto;

import java.util.List;

public class EstatisticasDTO {
    private long total;
    private long disponiveis;
    private long emprestados;
    private List<String> titulos;

    public EstatisticasDTO(long total, long disponiveis, long emprestados, List<String> titulos) {
        this.total = total;
        this.disponiveis = disponiveis;
        this.emprestados = emprestados;
        this.titulos = titulos;
    }

    public long getTotal() { return total; }
    public long getDisponiveis() { return disponiveis; }
    public long getEmprestados() { return emprestados; }
    public List<String> getTitulos() { return titulos; }
}

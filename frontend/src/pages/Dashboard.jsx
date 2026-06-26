import { useEffect, useState } from 'react';
import { api } from '../services/api';
import { FileText, BookCheck, BookX, Library } from 'lucide-react';
import jsPDF from 'jspdf';
import autoTable from 'jspdf-autotable';

export default function Dashboard() {
  const [stats,  setStats]  = useState({ total: 0, disponiveis: 0, emprestados: 0, titulos: [] });
  const [livros, setLivros] = useState([]);

  useEffect(() => {
    api.estatisticas().then(setStats);
    api.listar().then(setLivros);
  }, []);

  function gerarPDF() {
    const doc = new jsPDF();

    // Cabeçalho azul
    doc.setFillColor(37, 99, 235);
    doc.rect(0, 0, 210, 34, 'F');

    doc.setTextColor(255, 255, 255);
    doc.setFontSize(20);
    doc.setFont('helvetica', 'bold');
    doc.text('Biblioteca Digital', 14, 14);

    doc.setFontSize(11);
    doc.setFont('helvetica', 'normal');
    doc.text('Relatorio do Acervo', 14, 22);
    doc.text(`Gerado em: ${new Date().toLocaleString('pt-BR')}`, 14, 29);

    // Cards de resumo
    const cards = [
      { label: 'Total de Livros', valor: stats.total,       cor: [37, 99, 235]  },
      { label: 'Disponiveis',     valor: stats.disponiveis, cor: [22, 163, 74]  },
      { label: 'Emprestados',     valor: stats.emprestados, cor: [220, 38, 38]  },
    ];
    cards.forEach((c, i) => {
      const x = 14 + i * 62;
      doc.setFillColor(...c.cor);
      doc.roundedRect(x, 40, 58, 26, 3, 3, 'F');
      doc.setTextColor(255, 255, 255);
      doc.setFontSize(7.5);
      doc.setFont('helvetica', 'normal');
      doc.text(c.label, x + 4, 49);
      doc.setFontSize(18);
      doc.setFont('helvetica', 'bold');
      doc.text(String(c.valor), x + 4, 61);
    });

    doc.setTextColor(30, 30, 30);
    doc.setFontSize(13);
    doc.setFont('helvetica', 'bold');
    doc.text('Acervo Completo', 14, 76);

    // Tabela de livros
    autoTable(doc, {
      startY: 82,
      head: [['Titulo', 'Autor', 'Ano', 'Categoria', 'Status']],
      body: livros.map(l => [
        l.titulo,
        l.autor,
        l.ano ?? '-',
        l.categoria ?? '-',
        l.disponivel ? 'Disponivel' : 'Emprestado',
      ]),
      headStyles: {
        fillColor: [37, 99, 235],
        textColor: 255,
        fontStyle: 'bold',
        fontSize: 9,
        cellPadding: { top: 5, bottom: 5, left: 5, right: 5 },
      },
      alternateRowStyles: { fillColor: [245, 247, 251] },
      bodyStyles: {
        fontSize: 9,
        cellPadding: { top: 4, bottom: 4, left: 5, right: 5 },
        textColor: [30, 30, 30],
      },
      columnStyles: {
        0: { cellWidth: 55 },
        1: { cellWidth: 50 },
        2: { cellWidth: 22, halign: 'center' },
        3: { cellWidth: 30 },
        4: { cellWidth: 25, halign: 'center', fontStyle: 'bold' },
      },
      margin: { left: 14, right: 14 },
      didParseCell: (data) => {
        if (data.section === 'body' && data.column.index === 4) {
          data.cell.styles.textColor =
            data.cell.raw === 'Disponivel' ? [22, 163, 74] : [220, 38, 38];
        }
      },
    });

    // Rodapé
    const pageCount = doc.getNumberOfPages();
    for (let i = 1; i <= pageCount; i++) {
      doc.setPage(i);
      doc.setFontSize(8);
      doc.setTextColor(150, 150, 150);
      doc.text(
        `Biblioteca Digital — Pagina ${i} de ${pageCount}`,
        doc.internal.pageSize.getWidth() / 2,
        doc.internal.pageSize.getHeight() - 8,
        { align: 'center' }
      );
    }

    doc.save('relatorio-biblioteca-digital.pdf');
  }

  return (
    <div>
      <header className="page-header" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
        <div>
          <h1>Dashboard</h1>
          <p>Visao geral do acervo da biblioteca.</p>
        </div>
        <button className="primary" onClick={gerarPDF} style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
          <FileText size={16} /> Exportar PDF
        </button>
      </header>

      <section className="cards" style={{ gridTemplateColumns: 'repeat(3, minmax(0,1fr))' }}>
        <div className="card">
          <span style={{ display: 'flex', alignItems: 'center', gap: 6 }}><Library size={16} /> Total de Livros</span>
          <strong>{stats.total}</strong>
        </div>
        <div className="card" style={{ borderTop: '3px solid #16a34a' }}>
          <span style={{ display: 'flex', alignItems: 'center', gap: 6 }}><BookCheck size={16} color="#16a34a" /> Disponiveis</span>
          <strong style={{ color: '#16a34a' }}>{stats.disponiveis}</strong>
        </div>
        <div className="card" style={{ borderTop: '3px solid #dc2626' }}>
          <span style={{ display: 'flex', alignItems: 'center', gap: 6 }}><BookX size={16} color="#dc2626" /> Emprestados</span>
          <strong style={{ color: '#dc2626' }}>{stats.emprestados}</strong>
        </div>
      </section>

      <section style={{ marginTop: 28 }}>
        <div className="panel">
          <h2 style={{ margin: '0 0 16px' }}>Acervo Rapido</h2>
          <div className="table-scroll">
            <table>
              <thead>
                <tr><th>Titulo</th><th>Autor</th><th>Categoria</th><th>Status</th></tr>
              </thead>
              <tbody>
                {livros.map(l => (
                  <tr key={l.id}>
                    <td>{l.titulo}</td>
                    <td>{l.autor}</td>
                    <td>{l.categoria}</td>
                    <td>
                      <span className={l.disponivel ? 'badge-ok' : 'badge-err'}>
                        {l.disponivel ? 'Disponivel' : 'Emprestado'}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </section>
    </div>
  );
}

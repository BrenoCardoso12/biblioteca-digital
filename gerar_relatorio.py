"""
Relatorio academico em PDF – normas ABNT adaptadas
Execute: python gerar_relatorio.py
Requer:  pip install reportlab
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY, TA_RIGHT
from datetime import datetime

# ── Paleta ────────────────────────────────────────────────────────────────────
AZUL      = colors.HexColor('#2563EB')
AZUL_C    = colors.HexColor('#EFF6FF')
CINZA_F   = colors.HexColor('#F9FAFB')
CINZA_B   = colors.HexColor('#E5E7EB')
VERDE     = colors.HexColor('#16A34A')
PRETO     = colors.HexColor('#111827')
TEXTO     = colors.HexColor('#374151')
BRANCO    = colors.white

W, H = A4
MARGIN_L = 3 * cm   # ABNT: 3 cm esquerda
MARGIN_R = 2 * cm   # ABNT: 2 cm direita
MARGIN_T = 3 * cm   # ABNT: 3 cm superior
MARGIN_B = 2 * cm   # ABNT: 2 cm inferior
CONTENT_W = W - MARGIN_L - MARGIN_R

# ── Estilos ───────────────────────────────────────────────────────────────────
styles = getSampleStyleSheet()

FONTE = 'Times-Roman'
FONTE_B = 'Times-Bold'
FONTE_I = 'Times-Italic'
FONTE_BI = 'Times-BoldItalic'

capa_inst = ParagraphStyle('CapaInst',
    fontName=FONTE_B, fontSize=12, leading=16,
    alignment=TA_CENTER, textColor=PRETO, spaceAfter=4)

capa_titulo = ParagraphStyle('CapaTitulo',
    fontName=FONTE_B, fontSize=14, leading=20,
    alignment=TA_CENTER, textColor=PRETO, spaceAfter=6,
    spaceBefore=6)

capa_sub = ParagraphStyle('CapaSub',
    fontName=FONTE, fontSize=12, leading=16,
    alignment=TA_CENTER, textColor=TEXTO)

corpo = ParagraphStyle('Corpo',
    fontName=FONTE, fontSize=12, leading=18,
    alignment=TA_JUSTIFY, textColor=TEXTO,
    firstLineIndent=1.25*cm, spaceAfter=6)

corpo_sem_indent = ParagraphStyle('CorpoSI',
    fontName=FONTE, fontSize=12, leading=18,
    alignment=TA_JUSTIFY, textColor=TEXTO, spaceAfter=6)

titulo_sec = ParagraphStyle('TituloSec',
    fontName=FONTE_B, fontSize=12, leading=16,
    alignment=TA_LEFT, textColor=PRETO,
    spaceBefore=18, spaceAfter=6)

titulo_sub = ParagraphStyle('TituloSub',
    fontName=FONTE_B, fontSize=12, leading=16,
    alignment=TA_LEFT, textColor=TEXTO,
    spaceBefore=12, spaceAfter=4)

rodape_st = ParagraphStyle('Rodape',
    fontName=FONTE_I, fontSize=9, alignment=TA_CENTER, textColor=colors.HexColor('#9CA3AF'))


def hr():
    return HRFlowable(width='100%', thickness=0.5, color=CINZA_B, spaceBefore=6, spaceAfter=6)

def p(texto, estilo=None):
    return Paragraph(texto, estilo or corpo)

def sec(num, texto):
    return Paragraph(f'{num} {texto.upper()}', titulo_sec)

def subsec(num, texto):
    return Paragraph(f'{num} {texto}', titulo_sub)

# ── Numeração de páginas ───────────────────────────────────────────────────────
def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont(FONTE_I, 9)
    canvas.setFillColor(colors.HexColor('#9CA3AF'))
    # ABNT: número no canto superior direito a partir da folha de rosto
    if doc.page > 1:
        canvas.drawRightString(W - MARGIN_R, H - 1.5*cm, str(doc.page))
    canvas.restoreState()


def build():
    doc = SimpleDocTemplate(
        'relatorio_paradigmas_v2.pdf',
        pagesize=A4,
        leftMargin=MARGIN_L, rightMargin=MARGIN_R,
        topMargin=MARGIN_T,  bottomMargin=MARGIN_B,
        title='Relatorio de Paradigmas de Programacao',
        author='Breno Cardoso Vieira',
    )

    story = []

    # ══════════════════════════════════════════════════════════════════════════
    # CAPA  (ABNT NBR 14724)
    # ══════════════════════════════════════════════════════════════════════════
    story.append(Spacer(1, 1*cm))
    story.append(p('INSTITUICAO DE ENSINO', capa_inst))
    story.append(Spacer(1, 3*cm))

    story.append(p('BRENO CARDOSO VIEIRA', capa_inst))
    story.append(Spacer(1, 3*cm))

    story.append(p('BIBLIOTECA DIGITAL', capa_titulo))
    story.append(p(
        'Relatorio de Atividade Pratica Repositiva referente aos Paradigmas de '
        'Programacao: Procedural, Orientado a Objetos e Funcional',
        capa_sub
    ))

    story.append(Spacer(1, 5*cm))
    story.append(p('Disciplina: Paradigmas de Programacao', capa_sub))
    story.append(p('Modalidade: Individual', capa_sub))
    story.append(Spacer(1, 2*cm))
    story.append(p(f'Palmas – TO', capa_sub))
    story.append(p(datetime.now().strftime('%Y'), capa_sub))

    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # FOLHA DE ROSTO
    # ══════════════════════════════════════════════════════════════════════════
    story.append(Spacer(1, 1*cm))
    story.append(p('BRENO CARDOSO VIEIRA', capa_inst))
    story.append(Spacer(1, 3*cm))
    story.append(p('BIBLIOTECA DIGITAL', capa_titulo))
    story.append(p(
        'Relatorio de Atividade Pratica Repositiva referente aos Paradigmas de '
        'Programacao: Procedural, Orientado a Objetos e Funcional',
        capa_sub
    ))
    story.append(Spacer(1, 2*cm))

    nota_data = [[ Paragraph(
        'Atividade Pratica Repositiva apresentada como requisito '
        'avaliativo da disciplina de Paradigmas de Programacao. '
        'Sistema desenvolvido com Java/Spring Boot (backend) e '
        'React/Vite (frontend), demonstrando os tres paradigmas '
        'estudados na disciplina.',
        ParagraphStyle('nota', fontName=FONTE, fontSize=11, leading=16,
                       alignment=TA_JUSTIFY, textColor=TEXTO)
    )]]
    nota_t = Table(nota_data, colWidths=[CONTENT_W * 0.55])
    nota_t.setStyle(TableStyle([
        ('ALIGN',        (0,0), (-1,-1), 'RIGHT'),
        ('LEFTPADDING',  (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(Table([['',(nota_t)]], colWidths=[CONTENT_W*0.44, CONTENT_W*0.56]))

    story.append(Spacer(1, 4*cm))
    story.append(p('Palmas – TO', capa_sub))
    story.append(p(datetime.now().strftime('%Y'), capa_sub))

    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # SUMARIO
    # ══════════════════════════════════════════════════════════════════════════
    story.append(p('SUMARIO', capa_titulo))
    story.append(Spacer(1, 0.5*cm))

    sumario = [
        ('1', 'PARADIGMA PROCEDURAL',                   '4'),
        ('2', 'PARADIGMA ORIENTADO A OBJETOS',           '4'),
        ('2.1', 'Classe Livro',                          '4'),
        ('2.2', 'Classe Biblioteca',                     '5'),
        ('3', 'PARADIGMA FUNCIONAL',                     '5'),
        ('4', 'COMPARACAO DOS PARADIGMAS',               '6'),
        ('5', 'JUSTIFICATIVA PARA SISTEMA DE GRANDE PORTE', '6'),
        ('REFERENCIAS', '',                              '7'),
    ]

    def dot_row(num, titulo, pag):
        return [
            Paragraph(f'{num}', ParagraphStyle('s', fontName=FONTE, fontSize=12, leading=18)),
            Paragraph(titulo,   ParagraphStyle('s', fontName=FONTE, fontSize=12, leading=18)),
            Paragraph(pag,      ParagraphStyle('s', fontName=FONTE, fontSize=12, leading=18, alignment=TA_RIGHT)),
        ]

    sum_rows = [dot_row(n, t, p_) for n, t, p_ in sumario]
    sum_table = Table(sum_rows, colWidths=[1.2*cm, CONTENT_W - 1.2*cm - 1*cm, 1*cm])
    sum_table.setStyle(TableStyle([
        ('VALIGN',      (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING',  (0,0), (-1,-1), 3),
        ('BOTTOMPADDING',(0,0),(-1,-1), 3),
        ('LINEBELOW',   (0,0), (-1,-1), 0.3, colors.HexColor('#D1D5DB')),
    ]))
    story.append(sum_table)
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # DESENVOLVIMENTO
    # ══════════════════════════════════════════════════════════════════════════

    # 1. Procedural ────────────────────────────────────────────────────────────
    story.append(sec('1', 'PARADIGMA PROCEDURAL'))
    story.append(p(
        'A classe <b>AcervoFuncoes</b>, localizada no pacote '
        '<i>service.procedural</i>, concentra as cinco funcoes exigidas pelo '
        'enunciado — <b>cadastrar_livro()</b>, <b>listar_livros()</b>, '
        '<b>buscar_livro()</b>, <b>emprestar_livro()</b> e '
        '<b>devolver_livro()</b> — implementadas como metodos estaticos.'
    ))
    story.append(p(
        'Cada funcao recebe os dados por parametro e retorna um resultado, '
        'sem guardar estado interno. Os dados sao armazenados em listas simples '
        '(<i>List&lt;Livro&gt;</i>), respeitando a caracteristica procedural de '
        'separar dados e comportamento em unidades independentes.'
    ))
    story.append(p(
        'Esse estilo favorece a rastreabilidade: e possivel seguir a execucao '
        'passo a passo, uma instrucao de cada vez, de forma sequencial e linear, '
        'muito proxima da forma como a maquina processa as instrucoes.'
    ))

    # 2. OO ────────────────────────────────────────────────────────────────────
    story.append(sec('2', 'PARADIGMA ORIENTADO A OBJETOS'))

    story.append(subsec('2.1', 'Classe Livro'))
    story.append(p(
        'A entidade <b>Livro</b> modela o objeto do mundo real com seus '
        'atributos encapsulados (<i>titulo, autor, ano, categoria, disponivel</i>) '
        'acessiveis exclusivamente por getters e setters. Os metodos '
        '<b>emprestar()</b>, <b>devolver()</b> e <b>exibir_dados()</b> pertencem '
        'ao proprio objeto, que valida seu estado antes de qualquer alteracao — '
        'por exemplo, lancando uma excecao ao tentar emprestar um livro ja emprestado.'
    ))

    story.append(subsec('2.2', 'Classe Biblioteca'))
    story.append(p(
        'A classe <b>Biblioteca</b> gerencia o ciclo de vida do acervo, '
        'disponibilizando os metodos <b>adicionar_livro()</b>, '
        '<b>listar_livros()</b>, <b>buscar_livro()</b>, <b>remover_livro()</b>, '
        '<b>atualizar_livro()</b> e <b>gerar_relatorio()</b>. Ela se associa '
        'ao repositorio JPA via injecao de dependencia do framework Spring, '
        'demonstrando o conceito de <i>associacao entre objetos</i>. '
        'O encapsulamento e garantido porque nenhum controlador acessa o '
        'repositorio diretamente — toda operacao passa obrigatoriamente pela '
        'classe Biblioteca.'
    ))

    story.append(Spacer(1, 0.3*cm))
    oop_rows = [
        ['Conceito OOP',    'Onde aparece no projeto'],
        ['Encapsulamento',  'Atributos private com getters/setters em Livro'],
        ['Abstracao',       'Interface LivroRepository esconde detalhes de JPA/SQL'],
        ['Associacao',      'Biblioteca referencia LivroRepository e BibliotecaFuncional'],
        ['Validacao OO',    'emprestar()/devolver() lancam excecao em estado invalido'],
    ]
    t_oop = Table(oop_rows, colWidths=[4.5*cm, CONTENT_W - 4.5*cm])
    t_oop.setStyle(TableStyle([
        ('BACKGROUND',     (0,0), (-1,0), AZUL),
        ('TEXTCOLOR',      (0,0), (-1,0), BRANCO),
        ('FONTNAME',       (0,0), (-1,0), FONTE_B),
        ('FONTNAME',       (0,1), (0,-1), FONTE_B),
        ('FONTNAME',       (1,1), (1,-1), FONTE),
        ('FONTSIZE',       (0,0), (-1,-1), 10),
        ('LEADING',        (0,0), (-1,-1), 14),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [BRANCO, AZUL_C]),
        ('GRID',           (0,0), (-1,-1), 0.4, CINZA_B),
        ('TOPPADDING',     (0,0), (-1,-1), 5),
        ('BOTTOMPADDING',  (0,0), (-1,-1), 5),
        ('LEFTPADDING',    (0,0), (-1,-1), 8),
        ('VALIGN',         (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(KeepTogether([
        p('Quadro 1 – Conceitos de Orientacao a Objetos aplicados', corpo_sem_indent),
        t_oop,
        p('Fonte: elaborado pelo autor (2025).', ParagraphStyle('fonte',
            fontName=FONTE_I, fontSize=10, leading=14, alignment=TA_CENTER,
            textColor=TEXTO, spaceAfter=12)),
    ]))

    # 3. Funcional ─────────────────────────────────────────────────────────────
    story.append(sec('3', 'PARADIGMA FUNCIONAL'))
    story.append(p(
        'A classe <b>BibliotecaFuncional</b>, no pacote <i>service.funcional</i>, '
        'processa o acervo de forma declarativa usando a API de Streams do Java, '
        'sem alterar o estado dos objetos — caracteristica central da programacao '
        'funcional, conhecida como imutabilidade.'
    ))

    func_rows = [
        ['Operacao',  'Metodo implementado',        'Recurso Java utilizado'],
        ['filter',    'livros_disponiveis()',        'stream().filter(Livro::isDisponivel)'],
        ['filter',    'livros_emprestados()',        'stream().filter(l -> !l.isDisponivel())'],
        ['map',       'apenas_titulos()',            'stream().map(Livro::getTitulo)'],
        ['reduce',    'calcular_estatisticas()',     'stream().count() + filter + collect'],
    ]
    t_func = Table(func_rows, colWidths=[2.2*cm, 5.3*cm, CONTENT_W - 7.5*cm])
    t_func.setStyle(TableStyle([
        ('BACKGROUND',     (0,0), (-1,0), VERDE),
        ('TEXTCOLOR',      (0,0), (-1,0), BRANCO),
        ('FONTNAME',       (0,0), (-1,0), FONTE_B),
        ('FONTNAME',       (0,1), (0,-1), FONTE_BI),
        ('TEXTCOLOR',      (0,1), (0,-1), VERDE),
        ('FONTNAME',       (1,1), (-1,-1), FONTE),
        ('FONTSIZE',       (0,0), (-1,-1), 10),
        ('LEADING',        (0,0), (-1,-1), 14),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [BRANCO, CINZA_F]),
        ('GRID',           (0,0), (-1,-1), 0.4, CINZA_B),
        ('TOPPADDING',     (0,0), (-1,-1), 5),
        ('BOTTOMPADDING',  (0,0), (-1,-1), 5),
        ('LEFTPADDING',    (0,0), (-1,-1), 8),
        ('VALIGN',         (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(KeepTogether([
        p('Quadro 2 – Operacoes funcionais implementadas com Java Streams', corpo_sem_indent),
        t_func,
        p('Fonte: elaborado pelo autor (2025).', ParagraphStyle('fonte',
            fontName=FONTE_I, fontSize=10, leading=14, alignment=TA_CENTER,
            textColor=TEXTO, spaceAfter=12)),
    ]))

    # 4. Comparação ────────────────────────────────────────────────────────────
    story.append(sec('4', 'COMPARACAO DOS PARADIGMAS'))
    story.append(p(
        'O Quadro 3 sintetiza as vantagens e desvantagens observadas na '
        'implementacao de cada paradigma neste projeto.'
    ))

    comp_rows = [
        ['Paradigma',          'Vantagens',                                    'Desvantagens'],
        ['Procedural',
         'Simples de ler e depurar; menor sobrecarga de abstracao; '
         'performance previsivel e rastreamento linear da execucao.',
         'Dificil de escalar; dados e logica separados artificialmente; '
         'baixa reutilizacao em sistemas grandes.'],
        ['Orientado\na Objetos',
         'Alta coesao e baixo acoplamento; modelagem proxima do mundo real; '
         'facilita trabalho em equipe e extensibilidade.',
         'Curva de aprendizado maior; pode gerar hierarquias de classes '
         'complexas e excessiva verbosidade.'],
        ['Funcional',
         'Codigo conciso e expressivo; sem efeitos colaterais; '
         'facil de testar e paralelizar com parallelStream().',
         'Pode ser menos intuitivo para iniciantes; streams encadeados '
         'exigem atencao a performance com grandes volumes.'],
    ]
    t_comp = Table(comp_rows, colWidths=[2.8*cm, (CONTENT_W-2.8*cm)/2, (CONTENT_W-2.8*cm)/2])
    t_comp.setStyle(TableStyle([
        ('BACKGROUND',     (0,0), (-1,0), PRETO),
        ('TEXTCOLOR',      (0,0), (-1,0), BRANCO),
        ('FONTNAME',       (0,0), (-1,0), FONTE_B),
        ('FONTNAME',       (0,1), (0,-1), FONTE_B),
        ('FONTNAME',       (1,1), (-1,-1), FONTE),
        ('FONTSIZE',       (0,0), (-1,-1), 10),
        ('LEADING',        (0,0), (-1,-1), 14),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [BRANCO, CINZA_F]),
        ('GRID',           (0,0), (-1,-1), 0.4, CINZA_B),
        ('TOPPADDING',     (0,0), (-1,-1), 5),
        ('BOTTOMPADDING',  (0,0), (-1,-1), 5),
        ('LEFTPADDING',    (0,0), (-1,-1), 8),
        ('VALIGN',         (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(KeepTogether([
        p('Quadro 3 – Comparacao entre os paradigmas de programacao', corpo_sem_indent),
        t_comp,
        p('Fonte: elaborado pelo autor (2025).', ParagraphStyle('fonte',
            fontName=FONTE_I, fontSize=10, leading=14, alignment=TA_CENTER,
            textColor=TEXTO, spaceAfter=12)),
    ]))

    # 5. Justificativa ─────────────────────────────────────────────────────────
    story.append(sec('5', 'JUSTIFICATIVA PARA SISTEMA DE GRANDE PORTE'))
    story.append(p(
        'Para um sistema real de grande porte, a abordagem mais adequada e a '
        '<b>hibrida: Orientacao a Objetos combinada com Programacao Funcional</b>, '
        'exatamente como foi implementado neste projeto com Java e Spring Boot.'
    ))
    story.append(p(
        'A Orientacao a Objetos organiza o dominio em entidades coesas (Livro, '
        'Biblioteca), facilita testes unitarios e permite que equipes distintas '
        'trabalhem em modulos independentes sem conflitos. O framework Spring '
        'ja impoem naturalmente esse estilo por meio da injecao de dependencia '
        'e inversao de controle.'
    ))
    story.append(p(
        'O Paradigma Funcional complementa o OO na camada de processamento de '
        'dados: as operacoes de filter, map e reduce sobre Streams tornam '
        'relatorios e consultas legiveis, sem efeitos colaterais, e sao '
        'facilmente paralelizaveis com <i>parallelStream()</i> quando o volume '
        'de dados cresce.'
    ))
    story.append(p(
        'O Paradigma Procedural e adequado para scripts de inicializacao ou '
        'utilitarios isolados, como a classe AcervoFuncoes demonstrada, mas '
        'nao escala para manter um sistema com centenas de entidades e equipes '
        'de desenvolvimento simultaneas.'
    ))

    # Referencias ──────────────────────────────────────────────────────────────
    story.append(PageBreak())
    story.append(p('REFERENCIAS', capa_titulo))
    story.append(Spacer(1, 0.5*cm))

    refs = [
        'DEITEL, Paul; DEITEL, Harvey. <b>Java: como programar</b>. 10. ed. Sao Paulo: Pearson, 2017.',
        'GAMMA, Erich et al. <b>Padroes de Projeto</b>: solucoes reutilizaveis de software orientado a objetos. Porto Alegre: Bookman, 2000.',
        'MARTIN, Robert C. <b>Codigo Limpo</b>: habilidades praticas do Agile Software. Rio de Janeiro: Alta Books, 2009.',
        'WALLS, Craig. <b>Spring in Action</b>. 6. ed. Shelter Island: Manning, 2022.',
        'ASSOCIACAO BRASILEIRA DE NORMAS TECNICAS. <b>NBR 14724</b>: informacao e documentacao – trabalhos academicos – apresentacao. Rio de Janeiro: ABNT, 2011.',
    ]

    ref_style = ParagraphStyle('Ref',
        fontName=FONTE, fontSize=12, leading=18,
        alignment=TA_JUSTIFY, textColor=TEXTO,
        leftIndent=0, firstLineIndent=0,
        spaceAfter=12)

    for ref in refs:
        story.append(Paragraph(ref, ref_style))

    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
    print('PDF gerado: relatorio_paradigmas_v2.pdf')


if __name__ == '__main__':
    build()

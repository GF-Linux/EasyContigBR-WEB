# Termos de uso — EasyContig BR (serviço web)

> **Versão de 21/12/2026** (a primeira é de 08/08/2026). Descreve o que o serviço
> **faz hoje**, verificado no código e na instância em produção — não o que se
> pretende que ele faça. Onde a política ainda não foi decidida, está escrito
> "EM ABERTO" em vez de uma promessa inventada.

O `LICENSE` governa **quem copia o código**. Este documento governa **quem
confia dado ao serviço** — o laboratório que envia `.ab1` para
`easycontigbr.com.br`. São relações diferentes, com leitores diferentes.

---

## 1. Quem responde pelo serviço e quem pode entrar

- **Instituição responsável:** Universidade Federal Rural do Rio de Janeiro
  (UFRRJ), por meio do Laboratório de Hemoparasitos e Vetores (LHV).
- **Criadores do EasyContig BR:** Gustavo Gonçalves Freitas e Maristela Peckle
  Peixoto. O programa é propriedade intelectual da UFRRJ.
- **Representante legal e responsável técnico da plataforma:** Gustavo Gonçalves
  Freitas, bolsista da UFRRJ ligado ao LHV. Cuida da manutenção dos dados, do
  servidor, das cópias de segurança e dos pedidos sobre os dados.

O acesso é por conta Google, e só entra quem está na lista da instalação:
contas `@ufrrj.br` e endereços autorizados um a um. A lista é conferida a cada
página: quem sai dela perde o acesso na hora.

## 2. O que o serviço guarda

- Os arquivos `.ab1`/`.abi`/`.scf` **como enviados**;
- O que o processamento produz: consenso, identificação, relatório
  (HTML/JSON/CSV) e árvore;
- O estado e as medidas de cada corrida (datas, contagens, qualidade, espaço);
- O que a pessoa **declara** no perfil: nome, laboratório, instituição,
  descrição, espécies, marcadores, endereços de portfólio e foto;
- Os pedidos de amostra feitos entre laboratórios dentro do site;
- O e-mail da conta, que também serve para avisos sobre o EasyContig BR. Quem não
  quiser recebê-los pode responder a qualquer um deles pedindo para sair.

**Cookies:** só um, o de sessão, que mantém a pessoa conectada por até 14 dias.
Não há rastreadores, análise de uso nem cookies de terceiros. As correções ainda
não exportadas de um cromatograma ficam só na aba do navegador, por até 12 horas,
e são apagadas ao sair da conta.

## 3. Para que os dados são usados, e por quanto tempo

- **Arquivos enviados e resultados das corridas:** servem para montar e reabrir as
  suas amostras, e podem ser usados para validar e melhorar o EasyContig BR na
  pesquisa de mestrado do responsável técnico, dentro da UFRRJ, com a autorização
  dos participantes. Não são publicados nem vendidos.
- **Prazo: sem prazo.** Desde 02/11/2026 não há apagamento automático.
- **Quem apaga é você.** O botão de apagar a corrida remove os arquivos e as
  amostras do banco no mesmo instante.
- **Backup: 30 dias.** Cópia diária às 03:15; uma corrida apagada ainda existe
  nas cópias por até 30 dias.
- Uma cópia do backup é puxada para uma máquina do responsável técnico, fora do
  servidor.

## 4. Onde o dado mora, e o que isso implica

O serviço roda numa **VPS comercial contratada (Locaweb), no Brasil**. Não é
infraestrutura da UFRRJ.

⚠️ **O disco não é cifrado em repouso.** Quem tem acesso administrativo à
máquina — o responsável técnico e, em tese, o fornecedor — alcança os arquivos.
Isso é uma característica da hospedagem escolhida, e está escrito aqui porque
quem envia sequenciamento não publicado tem o direito de saber antes de enviar.

O serviço foi desenhado para que migrar seja copiar uma pasta e trocar um
registro de DNS — não há banco gerenciado nem armazenamento de terceiro onde o
dado passe a morar fora do nosso alcance.

## 5. O que sai do servidor, e o que não sai

**Não sai:** as suas sequências. Nem para o NCBI, nem para lugar nenhum. O
BLAST roda **localmente**, contra bancos que já estão no servidor, e o código não
tem função que envie sequência ao NCBI (verificado em 21/12/2026).

**Sai:** o seu e-mail vai ao Google no momento do login, porque é ele quem
autentica. E o servidor **baixa** do NCBI sequências de referência públicas
quando um banco é montado — é uma consulta por táxon e marcador, nunca contém
dado seu.

## 6. O que outras pessoas do serviço veem

Desde 2026-08-08, **entrar no site já cadastra a pessoa no diretório `/labs`**,
visível a qualquer outra pessoa autenticada. O que aparece:

- o nome que a pessoa declarou no perfil — ou, se não declarou, o nome da conta
  Google dela; sem nenhum dos dois, o cartão diz "perfil sem nome";
- laboratório, instituição, descrição, espécies, marcadores e portfólio, **se
  declarados**;
- a foto, se enviada.

**Nunca aparece:** o seu e-mail, os nomes das suas corridas, os seus arquivos,
nem o que o BLAST achou. O diretório mostra declaração, nunca atividade.

⚠️ **EM ABERTO:** hoje não há como sair do diretório sem deixar de usar o
serviço.

## 7. O que o resultado é — e o que não é

O EasyContig BR monta contigs a partir de leituras Sanger e sugere identificação
comparando com bancos de referência. É **instrumento de apoio à pesquisa**.

- **Não é diagnóstico.** Não substitui laudo, nem decisão clínica, nem
  conclusão de quem assina o trabalho.
- **Não valida a escolha da referência.** Se o banco escolhido não contém o
  organismo, "sem acerto" significa "não está neste banco" — e não "não é isso".
- A responsabilidade científica pela interpretação é de quem publica.

## 8. Sem garantia

O serviço é oferecido **como está**, sem garantia de disponibilidade,
integridade ou adequação a qualquer finalidade. É mantido por uma equipe de
laboratório, não por uma operação com plantão. Guarde cópia do que você enviar.

## 9. O que ainda não foi decidido

Estas perguntas estão abertas de propósito. Inventar resposta aqui seria pior
que registrar a lacuna:

- **Quem pode apagar o dado de quem?** Hoje cada conta apaga só o que é dela.
  Não há administrador com poder de apagar dado alheio, nem procedimento para
  quando alguém deixa o laboratório.
- **O que acontece quando a pessoa sai da UFRRJ?** A conta perde acesso, mas o
  dado dela continua guardado, sem prazo.
- **Em quanto tempo os envolvidos são avisados de um incidente.** Quem responde
  pelo serviço está na seção 1.
- **O canal do encarregado de dados (LGPD)**, e se a base passa para
  infraestrutura da universidade.
- Se sequenciamento de amostra animal com metadado de origem exige tratamento
  próprio.
- Se e como o serviço se abre para fora da UFRRJ, que é a pergunta que a
  PolyForm cobre mal.

## 10. Mudanças

Este documento muda junto com o serviço. O histórico fica no repositório —
cada alteração é um commit datado, e não uma versão que substitui a anterior em
silêncio.

---

**Contato:** Gustavo Gonçalves Freitas — LHV/UFRRJ, lhvufrrj@gmail.com.
**Última verificação contra o código em produção:** 21/12/2026.

# Click Certo - site de instalacao e guia

Versao da extensao distribuida: 0.6.4

Desenvolvido por Professor João Carlos. Copyright (c) 2026.

## Como testar

Abra `index.html` no Google Chrome. As paginas sao estaticas e os arquivos estao neste pacote.
Para validar em HTTP local, execute `python -m http.server 8000` nesta pasta e abra `http://localhost:8000`.

## Como hospedar

Publique todos os arquivos desta pasta juntos em uma hospedagem estatica autorizada. Por exemplo, em um repositório GitHub Pages. O arquivo de download deve permanecer em `downloads/Click-Certo-0.6.4.zip`.

A pagina contem uma referencia ao Portal do Professor, mas nao armazena suas credenciais. Uma hospedagem publica torna o pacote da extensao acessivel a quem souber o link: escolha onde compartilhar com cuidado e verifique as normas institucionais. O meta noindex nao e controle de acesso.

## Conteudo

- index.html: pagina inicial
- instalar/: seis paginas sequenciais de instalacao
- guia.html: guia com demonstracao interativa (dados ficticios)
- ajuda.html: perguntas frequentes
- atualizar.html: cuidados para preservar a instalacao existente
- privacidade.html: creditos e uso de dados
- assets/: estilos, script e icones originais
- downloads/: arquivo ZIP para instalacao

O Chrome nao permite links normais diretos para chrome://extensions. Use o botao Copiar endereco, na terceira etapa. Instalacoes manuais nao recebem atualizacoes automaticas.

## Novidade na 0.6.4

A busca do Portal do Professor agora inclui um filtro visual de Situação: Todas / Liberadas (verde) / Bloqueadas (cadeado). Ele atua apenas nas linhas exibidas e não altera dados do GV.

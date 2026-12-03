"""Every user-facing string, in both languages.

Two rules keep this honest:

  * Nothing in render.py or build.py prints a bare English sentence. If a
    string reaches a reader, it lives here, in both languages.
  * The Spanish is written for a Latin American baseball audience, not
    translated word-for-word from the English. A strikeout is a *ponche*,
    ERA is *efectividad*, innings pitched are *entradas lanzadas*, and a
    starting pitcher is an *abridor*. Rendering those as literal
    translations of the English terms would read as machine output to
    exactly the people this is for.

Dates are formatted from the tables below rather than via the C locale,
because a GitHub runner has no guarantee of having es_ES installed and a
silent fall back to English dates is the kind of half-translation that makes
a site look abandoned.
"""
from __future__ import annotations

# Only English is published. The Spanish column below is kept rather than
# deleted: every string already has a translation, so switching the site back
# to two languages is one entry in this tuple — but nothing renders it today,
# and a half-built /es/ tree is worse than none.
LANGS = ("en",)
ALL_LANGS = ("en", "es")

# The play card's argument, assembled from the structured reasons that
# find_plays stores. Same numbers, two languages.
REASONS = {
    "en": {
        "consensus": "Vig-free consensus across <b>{books} books</b> is {fair} ({pct} to win)",
        "best_price": "Best number on the board is <b>{price} at {book}</b>",
        "books_shorter": "<b>{shorter} of {books}</b> books price this shorter than we're getting it",
        "edge": "Expected value at that price: <b>+{edge}%</b> per unit risked",
        "consensus_number": "Consensus number is {point} — books off that number were excluded",
    },
    "es": {
        "consensus": "El consenso sin vigorish entre <b>{books} casas</b> es {fair} ({pct} de ganar)",
        "best_price": "El mejor número disponible es <b>{price} en {book}</b>",
        "books_shorter": "<b>{shorter} de {books}</b> casas lo pagan más corto de lo que lo estamos tomando",
        "edge": "Valor esperado a ese precio: <b>+{edge}%</b> por unidad arriesgada",
        "consensus_number": "El número de consenso es {point} — se excluyeron las casas fuera de ese número",
    },
}

MONTHS = {
    "en": ["January", "February", "March", "April", "May", "June", "July",
           "August", "September", "October", "November", "December"],
    "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
           "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
}
WEEKDAYS = {
    "en": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
    "es": ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"],
}

T = {
    # ---- navigation and chrome
    "nav_tonight":  {"en": "Today's Games",  "es": "Juegos de hoy"},
    "ev_label":     {"en": "EV", "es": "VE"},
    "close":        {"en": "Close", "es": "Cerrar"},
    "nav_board":    {"en": "Board",          "es": "Pizarra"},
    "nav_pitchers": {"en": "Pitchers Prop",  "es": "Props de lanzadores"},
    "nav_slate":    {"en": "MLB board",      "es": "Pizarra MLB"},
    "nav_about":    {"en": "How It Works",   "es": "Cómo funciona"},
    "foot_accuracy": {"en": "Accuracy",       "es": "Precisión"},
    "nav_why":      {"en": "Why it's free",  "es": "Por qué es gratis"},
    "lang_other":   {"en": "Español",        "es": "English"},

    # ---- status strip
    # Sourced from board.json's generated_at: the moment the morning run
    # priced the games. The prop boards are rebuilt later in the day by a
    # different job, so this stamps the main board, not those.
    "foot_stamp":   {"en": "Board priced {v} ET",
                     "es": "Pizarra valorada {v} ET"},
    "pts":          {"en": "pts",            "es": "pts"},

    # ---- the board card
    "winprob":      {"en": "{team} win prob", "es": "Prob. victoria {team}"},
    "market":       {"en": "market",          "es": "mercado"},
    "vs_market":    {"en": "{v} pts vs market", "es": "{v} pts vs mercado"},
    "off_market":   {"en": "{v} pts off market", "es": "{v} pts fuera del mercado"},
    "agree_market": {"en": "in line with the market",
                     "es": "en línea con el mercado"},
    "market_na":    {"en": "market n/a",      "es": "sin mercado"},
    "final":        {"en": "Final {v}",       "es": "Final {v}"},
    "scheduled":    {"en": "Scheduled",       "es": "Programado"},
    "tbd":          {"en": "TBD",             "es": "Por definir"},
    "starts":       {"en": "{n} start{s}",    "es": "{n} apertura{s}"},
    "thin_sample":  {"en": "thin sample",     "es": "muestra escasa"},
    "era":          {"en": "ERA",             "es": "EFE"},
    "ip":           {"en": "IP",              "es": "EL"},
    "flagnote": {
        "en": "&#9888; Flagged as our error — {v} pts of disagreement is a bug, "
              "not an opportunity. Not eligible to become a play.",
        "es": "&#9888; Marcado como error nuestro — {v} pts de discrepancia es un "
              "fallo, no una oportunidad. No puede convertirse en jugada.",
    },
    "at_home":     {"en": "at home",     "es": "en casa"},
    "on_the_road": {"en": "on the road", "es": "de visita"},
    "rec_line":    {"en": "{wl} &middot; {split} {venue}",
                    "es": "{wl} &middot; {split} {venue}"},
    "market_tick": {"en": "Where the market has it",
                    "es": "Dónde lo tiene el mercado"},
    "market_fav":  {"en": "Market {pct} {team}", "es": "Mercado {pct} {team}"},
    "lean_on":     {"en": "{v} on {team}",       "es": "{v} en {team}"},
    "empty_board": {
        "en": "No games rated today. The board fills in every morning there's a slate.",
        "es": "Hoy no hay juegos evaluados. La pizarra se llena cada mañana que haya cartelera.",
    },

    # Market names. Baseball calls a spread a run line; nothing else does.
    # These are keys rather than literals so the renderer never has to know
    # which sport it is drawing.
    "mkt_moneyline": {"en": "Moneyline",  "es": "Línea de dinero"},
    "mkt_spread":    {"en": "Spread",     "es": "Hándicap"},
    "mkt_run_line":  {"en": "Run line",   "es": "Línea de carreras"},
    "mkt_total":     {"en": "Total",      "es": "Total"},
    "market_only":   {"en": "market only", "es": "solo mercado"},
    "board_empty":   {"en": "No games on the board tonight.",
                      "es": "No hay partidos en el tablero esta noche."},
    # ---- the canvas card
    "cv_winprob":    {"en": "{who} win prob", "es": "prob. victoria {who}"},
    "cv_market":     {"en": "market {v}", "es": "mercado {v}"},
    "cv_edge":       {"en": "{v} edge", "es": "ventaja {v}"},
    "cal_ats":       {"en": "Our side ATS: {r}", "es": "Nuestro lado ATS: {r}"},
    "res_final":   {"en": "Final", "es": "Final"},
    "res_live":    {"en": "Live", "es": "En vivo"},
    "res_covered": {"en": "Covered", "es": "Cubrió"},
    "res_missed":  {"en": "Missed", "es": "Falló"},
    "res_push":    {"en": "Push", "es": "Push"},
    "res_covering": {"en": "Covering", "es": "Cubriendo"},
    "res_not_covering": {"en": "Not covering", "es": "No cubre"},
    "res_not_counted": {"en": "Added after tip-off \u00b7 not counted in the record",
                        "es": "Añadido tras el inicio \u00b7 no cuenta en el récord"},
    "cv_cover":      {"en": "{team} {line} to cover", "es": "{team} {line} cubre"},
    "cv_mkt_cover":  {"en": "market {v} to cover", "es": "mercado {v} cubre"},
    "cv_ptedge":     {"en": "{v} pt edge", "es": "ventaja {v} pts"},
    "cv_fade":       {"en": "{v} fade", "es": "{v} en contra"},
    "cv_noedge":     {"en": "no edge", "es": "sin ventaja"},
    # ---- the starter comparison table
    "sp_head":       {"en": "Probable pitchers", "es": "Abridores probables"},
    "sp_wl":         {"en": "W-L", "es": "G-P"},
    "sp_era":        {"en": "ERA", "es": "EFE"},
    "sp_whip":       {"en": "WHIP", "es": "WHIP"},
    "sp_ip":         {"en": "IP", "es": "IL"},
    "sp_h":          {"en": "H", "es": "H"},
    "sp_k":          {"en": "K", "es": "P"},
    "sp_bb":         {"en": "BB", "es": "BB"},
    "sp_hr":         {"en": "HR", "es": "HR"},
    # ---- the hitters table
    "bvp_line":      {"en": "vs {who}: {h}-{ab}, {hr} HR, {k} K &middot; {avg}",
                      "es": "ante {who}: {h}-{ab}, {hr} HR, {k} P &middot; {avg}"},
    "bvp_never":     {"en": "has not faced {who}",
                      "es": "no ha enfrentado a {who}"},
    "lu_head":       {"en": "{team} hitters vs {who}",
                      "es": "Bateadores de {team} ante {who}"},
    "lu_hitters":    {"en": "Hitters", "es": "Bateadores"},
    "lu_hab":        {"en": "H-AB", "es": "H-VB"},
    "lu_hr":         {"en": "HR", "es": "HR"},
    "lu_rbi":        {"en": "RBI", "es": "CI"},
    "lu_k":          {"en": "K", "es": "P"},
    "lu_avg":        {"en": "AVG", "es": "PROM"},
    "lu_note":       {"en": "Career, and not tonight's batting order &mdash; "
                            "lineups post about two hours before first pitch "
                            "and this board is built in the morning. Club "
                            "regulars, most plate appearances against him "
                            "first.",
                      "es": "De por vida, y no el orden al bate de hoy "
                            "&mdash; las alineaciones salen unas dos horas "
                            "antes del primer lanzamiento y este tablero se "
                            "arma por la mañana. Regulares del club, primero "
                            "los de más apariciones ante él."},
    "pnl_prices":    {"en": "Prices", "es": "Precios"},
    "cv_detail":     {"en": "Game detail +", "es": "Detalle del partido +"},
    "nfl_allgames":  {"en": "All games", "es": "Todos los partidos"},
    "nfl_pickgame":  {"en": "Jump to a game", "es": "Ir a un partido"},
    "nfl_proj":      {"en": "Our projection", "es": "Nuestra proyección"},
    "nfl_chance":    {"en": "Anytime TD chance", "es": "Prob. TD en cualquier momento"},
    "nfl_last":      {"en": "Last {n} game{s}", "es": "Últimos {n} partido{s}"},
    "nfl_base":      {"en": "per game", "es": "por partido"},
    "nfl_defence":   {"en": "Defence", "es": "Defensa"},
    "nfl_allows":    {"en": "{opp} allow", "es": "{opp} permite"},
    "nfl_league":    {"en": "league average", "es": "promedio de la liga"},
    "nfl_clears":    {"en": "over {v}", "es": "sobre {v}"},
    "nfl_scored":    {"en": "scored", "es": "anotó"},
    "nfl_detail":    {"en": "Player detail +", "es": "Detalle del jugador +"},
    "cv_noline":     {"en": "no line posted", "es": "sin línea publicada"},
    "cv_clears":     {"en": "clears our {v}", "es": "supera nuestro {v}"},
    "cv_prop_detail":{"en": "Prop detail +", "es": "Detalle del prop +"},
    "card_more":     {"en": "Form, head to head and props",
                      "es": "Forma, historial y props"},

    # ---- the +EV page. The prose lives in ev.body.html; these are the
    # strings render.py builds tables and worked examples out of.
    # ---- the batter home-run board
    "nav_batters":   {"en": "Home runs", "es": "Jonrones"},
    "nav_hits":      {"en": "Hits", "es": "Hits"},
    "bat_empty":     {"en": "No probable starters listed yet. This board fills "
                            "in once tonight's pitchers are announced.",
                      "es": "Aún no hay abridores probables. Esta pizarra se "
                            "llena cuando se anuncien los lanzadores."},
    "bat_facing":    {"en": "facing {who}{hand}, who allows a home run to "
                            "{rate}% of the batters he faces",
                      "es": "ante {who}{hand}, que permite jonrón al {rate}% "
                            "de los bateadores que enfrenta"},
    "bat_season":    {"en": "{hr} HR in {pa} plate appearances &middot; {rate}%",
                      "es": "{hr} JR en {pa} apariciones &middot; {rate}%"},
    "bat_park":      {"en": "park {v}", "es": "parque {v}"},
    "bat_ungraded":  {"en": "Nothing graded yet. Every projection on this page "
                            "is checked the following morning against the "
                            "batter&rsquo;s own season total, and what it "
                            "promised will appear here whether it was right "
                            "or not.",
                      "es": "Aún no hay nada calificado. Cada proyección se "
                            "verifica a la mañana siguiente contra el total de "
                            "la temporada del bateador, y lo prometido "
                            "aparecerá aquí, acertado o no."},
    "bat_cal":       {"en": "Across {n} graded bats this model promised "
                            "<b>{exp}%</b> and delivered <b>{act}%</b>.",
                      "es": "En {n} bateadores calificados este modelo "
                            "prometió <b>{exp}%</b> y entregó <b>{act}%</b>."},
    "bat_n":         {"en": "bats", "es": "bateadores"},
    "bat_promised":  {"en": "promised", "es": "prometido"},
    "bat_delivered": {"en": "delivered", "es": "entregado"},

    # ---- the hits board
    "hit_empty":     {"en": "No probable starters listed yet. This board "
                            "fills in once tonight's pitchers are announced.",
                      "es": "Aún no hay lanzadores probables. Esta pizarra se "
                            "llena cuando se anuncien los abridores."},
    "hit_season":    {"en": "{h} hits in {pa} PA ({rate}%)",
                      "es": "{h} hits en {pa} AP ({rate}%)"},
    "hit_facing":    {"en": "Facing {who}{hand} — allows a hit to {rate}% "
                            "of the batters he faces",
                      "es": "Contra {who}{hand} — permite hit al {rate}% "
                            "de los bateadores"},
    "hit_park":      {"en": "Park {v}", "es": "Estadio {v}"},
    "hit_ungraded":  {"en": "Not graded yet. Every projection on this board "
                            "is settled the next morning.",
                      "es": "Aún sin calificar. Cada proyección se resuelve "
                            "a la mañana siguiente."},
    "hit_count":     {"en": "{n} batter{s} rated", "es": "{n} bateadores calificados"},

    # ---- the four NFL yardage/touchdown boards
    "nav_pass":     {"en": "Passing", "es": "Pases"},
    "nav_rush":     {"en": "Rushing", "es": "Carreras"},
    "nav_recv":     {"en": "Receiving", "es": "Recepciones"},
    "nav_nfltd":    {"en": "Touchdowns", "es": "Touchdowns"},
    "nfl_empty":    {"en": "No games scheduled yet. This board fills in "
                           "once the week's fixtures are posted.",
                     "es": "Aún no hay partidos. Esta pizarra se llena "
                           "cuando se publiquen los encuentros."},
    "nfl_lastyear": {"en": "Running entirely on last season. This "
                           "season has not played a single game yet for "
                           "any player on this board.",
                     "es": "Basado por completo en la temporada pasada. "
                           "Esta temporada aún no ha jugado ningún "
                           "partido para nadie en esta pizarra."},
    "nfl_vs":       {"en": "vs {opp} — allows {allowed} a game, league "
                           "average {league}",
                     "es": "vs {opp} — permite {allowed} por partido"},
    "nfl_ungraded": {"en": "Not graded yet. Every projection on this board "
                           "is settled once its game has finished.",
                     "es": "Aún sin calificar."},
    "nfl_count":    {"en": "{n} player{s} rated",
                     "es": "{n} jugadores calificados"},
    "nfl_acc_headline": {"en": "<strong>{mae}</strong> yards off, on "
                               "average, over {n} projection{s}.",
                         "es": "<strong>{mae}</strong> yardas de error, "
                               "en promedio, en {n} proyecciones."},
    "nfl_acc_compare": {"en": "On the {bn} where a baseline exists: "
                              "<strong>{comp}</strong> adjusted against "
                              "<strong>{base}</strong> unadjusted "
                              "&mdash; {verdict}.",
                        "es": "De las {bn} donde existe una base: "
                              "<strong>{comp}</strong> ajustado contra "
                              "<strong>{base}</strong> sin ajustar "
                              "&mdash; {verdict}."},
    "nfl_acc_earning": {"en": "the opponent adjustment is earning its place",
                        "es": "el ajuste por rival está justificando "
                              "su lugar"},
    "nfl_acc_not_earning": {"en": "the opponent adjustment is not "
                                  "earning its place",
                            "es": "el ajuste por rival no está "
                                  "justificando su lugar"},

    # ---- the home-run board
    "hr_empty":      {"en": "No probable starters listed yet. This board fills "
                            "in once tonight's pitchers are announced.",
                      "es": "Aún no hay abridores probables. Esta pizarra se "
                            "llena cuando se anuncien los lanzadores."},
    "hr_allows":     {"en": "Allows", "es": "Permite"},
    "hr_lineup":     {"en": "{team} hit", "es": "{team} conecta"},
    "hr_per9_unit":  {"en": "per 9 innings", "es": "por 9 entradas"},
    "hr_pergame_unit": {"en": "per game", "es": "por juego"},
    "hr_league":     {"en": "league {v}", "es": "liga {v}"},
    "hr_season":     {"en": "{hr} allowed in {ip} innings",
                      "es": "{hr} permitidos en {ip} entradas"},
    "hr_too_few":    {"en": "Under twenty innings this season, so this rate is "
                            "shown but not ranked.",
                      "es": "Menos de veinte entradas esta temporada, así que "
                            "esta tasa se muestra pero no se clasifica."},
    "hr_v_high":     {"en": "gives them up", "es": "los permite"},
    "hr_v_low":      {"en": "keeps them in", "es": "los contiene"},
    "hr_v_ordinary": {"en": "ordinary", "es": "normal"},

    # ---- the form table
    "form_empty":    {"en": "No finished games stored for this league yet. "
                            "This table fills in as results come in.",
                      "es": "Aún no hay juegos terminados guardados para esta "
                            "liga. Esta tabla se llena con los resultados."},
    "form_club":     {"en": "Club", "es": "Equipo"},
    "form_record":   {"en": "Record", "es": "Récord"},
    "form_pct":      {"en": "Win %", "es": "% de victorias"},

    "ev_n_plays":    {"en": "{n} play{s}", "es": "{n} jugada{s}"},
    "ev_decimal":    {"en": "decimal", "es": "decimal"},
    "ev_implies":    {"en": "implies", "es": "implica"},
    "ev_returns":    {"en": "$100 returns", "es": "$100 devuelve"},
    "ev_no_board":   {"en": "No board priced yet today.",
                      "es": "Hoy todavía no hay pizarra."},
    "ev_best_price": {"en": "best price", "es": "mejor precio"},
    "ev_which_implies": {"en": "which implies", "es": "lo que implica"},
    "ev_books_say":  {"en": "what {n} books say once the vig is stripped out",
                      "es": "lo que dicen {n} casas sin el vigorish"},
    "ev_chance_paid": {"en": "a {pct}% chance, paid at {dec}",
                       "es": "una probabilidad de {pct}%, pagada a {dec}"},
    "ev_example_read": {"en": "That is <b>${back}</b> back for every $100 "
                              "risked, on average &mdash; <b>{ev}% EV</b>. It "
                              "says nothing whatever about whether this "
                              "particular bet wins.",
                        "es": "Son <b>${back}</b> por cada $100 arriesgados, "
                              "en promedio &mdash; <b>{ev}% de EV</b>. No dice "
                              "absolutamente nada sobre si esta apuesta gana."},
    "ev_minutes":    {"en": "{n} min", "es": "{n} min"},
    "ev_consensus_point": {"en": "consensus point", "es": "número de consenso"},
    "ev_n_others":   {"en": "{n} others", "es": "{n} otras"},
    "ev_one_unit":   {"en": "1 unit", "es": "1 unidad"},
    "ev_at":         {"en": "at", "es": "en"},
    "ev_yes":        {"en": "Yes", "es": "Sí"},
    "ev_no":         {"en": "No", "es": "No"},

    "ev_g_today_n":  {"en": "Today only", "es": "Solo hoy"},
    "ev_g_today_w":  {"en": "An edge measured four days out is mostly noise, "
                            "and it can never land inside the closing-line "
                            "window, so it could never be graded honestly.",
                      "es": "Una ventaja medida con cuatro días de "
                            "anticipación es casi todo ruido, y nunca cae "
                            "dentro de la ventana de la línea de cierre."},
    "ev_g_stale_n":  {"en": "Drop stale books", "es": "Descartar casas viejas"},
    "ev_g_stale_w":  {"en": "A book that has not moved in this long is not "
                            "quoting today&rsquo;s market. Stale prices are "
                            "the single biggest source of edges that are not "
                            "there.",
                      "es": "Una casa que no se ha movido en este tiempo no "
                            "está cotizando el mercado de hoy. Los precios "
                            "viejos son la mayor fuente de ventajas falsas."},
    "ev_g_books_n":  {"en": "Enough books", "es": "Suficientes casas"},
    "ev_g_books_w":  {"en": "Below this there is no consensus to measure "
                            "against, only noise wearing a "
                            "consensus&rsquo;s clothes.",
                      "es": "Por debajo de esto no hay consenso contra el cual "
                            "medir, solo ruido disfrazado de consenso."},
    "ev_g_point_n":  {"en": "One number at a time", "es": "Un número a la vez"},
    "ev_g_point_w":  {"en": "For run lines and totals, only books sitting on "
                            "the most common number are compared. Measuring "
                            "&minus;1.5 against &minus;2.5 is not a "
                            "measurement.",
                      "es": "En hándicaps y totales solo se comparan las casas "
                            "sobre el número más común. Medir &minus;1.5 "
                            "contra &minus;2.5 no es una medición."},
    "ev_g_devig_n":  {"en": "Strip the vig", "es": "Quitar el vigorish"},
    "ev_g_devig_w":  {"en": "Both sides of every book&rsquo;s quote are "
                            "converted to a vig-free pair. The power method "
                            "corrects for books loading extra margin onto "
                            "longshots; the naive method would fill the card "
                            "with +300 dogs.",
                      "es": "Ambos lados de cada cotización se convierten a un "
                            "par sin vigorish. El método de potencia corrige "
                            "el margen extra que las casas cargan sobre los no "
                            "favoritos."},
    "ev_g_band_n":   {"en": "Price band", "es": "Rango de precio"},
    "ev_g_band_w":   {"en": "Taste, and admitted as taste. Outside this band "
                            "are prices this site does not want to be in the "
                            "business of recommending.",
                      "es": "Gusto, y admitido como gusto. Fuera de este rango "
                            "hay precios que este sitio no quiere recomendar."},
    "ev_g_loo_n":    {"en": "Leave one out", "es": "Excluir la casa apostada"},
    "ev_g_loo_w":    {"en": "The fair price averages every book <em>except the "
                            "one we would be betting</em>. Include it and the "
                            "outlier drags the consensus toward itself, "
                            "manufacturing the very edge being measured.",
                      "es": "El precio justo promedia todas las casas "
                            "<em>menos aquella en la que apostaríamos</em>. "
                            "Incluirla arrastra el consenso hacia el valor "
                            "atípico y fabrica la ventaja que se mide."},
    "ev_g_ev_n":     {"en": "Expected value", "es": "Valor esperado"},
    "ev_g_ev_w":     {"en": "The gap between the best price and the fair "
                            "price, as a ratio. This is the +EV number.",
                      "es": "La diferencia entre el mejor precio y el precio "
                            "justo, como proporción. Este es el número +EV."},
    "ev_g_pp_n":     {"en": "Probability points", "es": "Puntos de probabilidad"},
    "ev_g_pp_w":     {"en": "And the same gap in percentage points. Both have "
                            "to clear. Ratios flatter longshots: a +200 dog "
                            "reaches 5% EV on a 1.7-point edge while a "
                            "&minus;200 favourite needs nearly three.",
                      "es": "Y la misma diferencia en puntos porcentuales. "
                            "Ambos deben superarse. Las proporciones favorecen "
                            "a los no favoritos: un +200 llega a 5% de EV con "
                            "1.7 puntos, un &minus;200 necesita casi tres."},
    "ev_g_ceiling_n": {"en": "Sanity ceiling", "es": "Techo de cordura"},
    "ev_g_ceiling_w": {"en": "Above this it is not an edge, it is a data "
                             "problem &mdash; a stale line, a mismatched "
                             "number, a book quoting a different game. Logged "
                             "and thrown away rather than posted.",
                       "es": "Por encima de esto no es una ventaja, es un "
                             "problema de datos. Se registra y se descarta."},

    "ev_c_side_n":   {"en": "One side per game", "es": "Un lado por juego"},
    "ev_c_side_w":   {"en": "Two sides of one event is correlated risk dressed "
                            "up as diversification.",
                      "es": "Dos lados del mismo evento es riesgo "
                            "correlacionado disfrazado de diversificación."},
    "ev_c_league_n": {"en": "Per league", "es": "Por liga"},
    "ev_c_league_w": {"en": "No league can take over the card, however good "
                            "its slate looks.",
                      "es": "Ninguna liga puede acaparar la cartelera."},
    "ev_c_day_n":    {"en": "Per day", "es": "Por día"},
    "ev_c_day_w":    {"en": "A short card is a feature. It stops a bad day "
                            "becoming fifteen losses.",
                      "es": "Una cartelera corta es una virtud. Evita que un "
                            "mal día se convierta en quince derrotas."},
    "ev_c_stake_n":  {"en": "Stake", "es": "Monto"},
    "ev_c_stake_w":  {"en": "Flat, on every play, always. Sizing by confidence "
                            "would make the record a story about the sizing.",
                      "es": "Plano, en cada jugada, siempre. Ajustar por "
                            "confianza convertiría el historial en una "
                            "historia sobre el monto."},

    "ev_f_books":    {"en": "Books pricing it, after the stale ones went",
                      "es": "Casas que lo cotizan, tras descartar las viejas"},
    "ev_f_best":     {"en": "Best price available", "es": "Mejor precio disponible"},
    "ev_f_band":     {"en": "Inside the price band", "es": "Dentro del rango"},
    "ev_f_fair":     {"en": "Fair price, excluding {book}",
                      "es": "Precio justo, excluyendo {book}"},
    "ev_f_ev":       {"en": "Expected value", "es": "Valor esperado"},
    "ev_f_pp":       {"en": "Probability points", "es": "Puntos de probabilidad"},
    "ev_f_posted":   {"en": "Posted?", "es": "¿Publicada?"},

    # ---- board card detail panel
    "pnl_form":      {"en": "Form", "es": "Forma"},
    "pnl_record":    {"en": "Record", "es": "Récord"},
    "pnl_last10":    {"en": "Last 10", "es": "Últimos 10"},
    "pnl_streak":    {"en": "Streak", "es": "Racha"},
    "pnl_won_n":     {"en": "won {n} in a row", "es": "{n} victorias seguidas"},
    "pnl_lost_n":    {"en": "lost {n} in a row", "es": "{n} derrotas seguidas"},
    "pnl_won_last":  {"en": "won its last", "es": "ganó el último"},
    "pnl_lost_last": {"en": "lost its last", "es": "perdió el último"},
    # ---- the scorecard head
    "sc_l10":        {"en": "L10 {w}-{l}", "es": "U10 {w}-{l}"},
    "sc_runs":       {"en": "{v} runs/g", "es": "{v} carreras/j"},
    # Says whose colour the chips are. A strip tinted "for the winner" would
    # tell a reader nothing the scores do not already say.
    "sc_chip_note":  {"en": "Green = {team} won &middot; last {date}, "
                            "{who} {score}",
                      "es": "Verde = ganaron los {team} &middot; \u00faltimo "
                            "{date}, {who} {score}"},
    # ---- the mirrored starter sheet
    # ---- first seven innings
    "f7_proj":     {"en": "Projected", "es": "Proyectado"},
    "f7_runs":     {"en": "runs", "es": "carreras"},
    "f7_over":     {"en": "Over {v}", "es": "M\u00e1s de {v}"},
    "f7_at":       {"en": "vs", "es": "vs"},
    "f7_away":     {"en": "at", "es": "en casa de"},
    "f7_working":  {"en": "How the number was built",
                    "es": "C\u00f3mo se arm\u00f3 el n\u00famero"},
    "f7_base":     {"en": "League, through 7", "es": "Liga, hasta la 7\u00aa"},
    "f7_offence":  {"en": "This lineup", "es": "Esta alineaci\u00f3n"},
    "f7_starter":  {"en": "Starter, {ip} innings of it",
                    "es": "Abridor, {ip} entradas de ellas"},
    "f7_pen":      {"en": "Bullpen, the other {ip}",
                    "es": "Bullpen, las otras {ip}"},
    "f7_park":     {"en": "Park", "es": "Parque"},
    "f7_empty":    {"en": "No starters posted yet, so nothing is projected.",
                    "es": "A\u00fan no hay abridores anunciados, as\u00ed que no "
                          "hay nada proyectado."},
    "f7_noshape":  {"en": "Too few graded innings to put a probability on a "
                          "line yet.",
                    "es": "A\u00fan hay muy pocas entradas calificadas para "
                          "poner una probabilidad sobre una l\u00ednea."},
    "f7_ungraded": {"en": "Nothing graded yet. Every projection is stored the "
                          "morning it goes up and settled against the "
                          "linescore.",
                    "es": "A\u00fan no hay nada calificado. Cada proyecci\u00f3n se "
                          "guarda la ma\u00f1ana que sale y se liquida contra "
                          "la pizarra de entradas."},
    "f7_mae":      {"en": "Off by <b>{v}</b> runs on average, over {n} graded "
                          "club-games.",
                    "es": "Un error medio de <b>{v}</b> carreras en {n} "
                          "equipo-juegos calificados."},
    "f7_beats":    {"en": "Flat league average: {v}. Ours is closer.",
                    "es": "Promedio plano de la liga: {v}. El nuestro est\u00e1 "
                          "m\u00e1s cerca."},
    "f7_loses":    {"en": "Flat league average: {v}. Ours is <b>further "
                          "off</b> &mdash; the model is not earning its keep "
                          "yet.",
                    "es": "Promedio plano de la liga: {v}. El nuestro est\u00e1 "
                          "<b>m\u00e1s lejos</b>: el modelo todav\u00eda no se gana "
                          "el sitio."},
    "f7_level":    {"en": "Flat league average: {v}. Level with it.",
                    "es": "Promedio plano de la liga: {v}. Empatados."},
    "f7_band":     {"en": "Projected {lo}\u2013{hi} &middot; {n}",
                    "es": "Proyectado {lo}\u2013{hi} &middot; {n}"},
    "f7_band_top": {"en": "Projected {lo}+ &middot; {n}",
                    "es": "Proyectado {lo}+ &middot; {n}"},
    "f7_band_note": {"en": "Projected &rarr; scored. The clubs we put highest "
                           "have to actually score most, or the number is "
                           "the league average wearing a disguise.",
                     "es": "Proyectado &rarr; anotado. Los equipos que "
                           "ponemos m\u00e1s arriba tienen que anotar m\u00e1s de "
                           "verdad, o el n\u00famero es el promedio de la liga "
                           "disfrazado."},
    "f7_rung":     {"en": "Over {v} &middot; {n} graded",
                    "es": "M\u00e1s de {v} &middot; {n} calificados"},
    "f7_rung_note": {"en": "Said &rarr; happened. A probability is only a "
                           "price if the clubs given 44% went over about "
                           "44% of the time.",
                     "es": "Dicho &rarr; ocurrido. Una probabilidad solo es un "
                           "precio si los equipos a los que dimos 44% "
                           "pasaron cerca del 44% de las veces."},
    "f7_detail":   {"en": "How this was built +",
                    "es": "C\u00f3mo se arm\u00f3 +"},
    "nav_f7":      {"en": "First 7", "es": "Primeras 7"},
    "f7_count":    {"en": "{n} club-game{s} projected",
                    "es": "{n} equipo-juego{s} proyectado{s}"},
    "sv_head":       {"en": "Starter vs current lineup &middot; career",
                      "es": "Abridor vs alineaci\u00f3n actual &middot; carrera"},
    "sv_line":       {"en": "vs {team} &middot; {n} PA",
                      "es": "vs {team} &middot; {n} AP"},
    "sv_note":       {"en": "Longer bar = the starter has suppressed that "
                            "lineup more",
                      "es": "Barra m\u00e1s larga = el abridor ha dominado "
                            "m\u00e1s a esa alineaci\u00f3n"},
    "sv_k":          {"en": "K%", "es": "P%"},
    "sv_bb":         {"en": "BB%", "es": "BB%"},
    "sv_avg":        {"en": "AVG", "es": "PROM"},
    "sv_xwoba":      {"en": "xwOBA", "es": "xwOBA"},
    "sv_rhp":        {"en": "RHP", "es": "LD"},
    "sv_lhp":        {"en": "LHP", "es": "LZ"},
    "sv_none":       {"en": "He has not faced these hitters.",
                      "es": "No se ha enfrentado a estos bateadores."},
    "sv_xwoba_note": {"en": "xwOBA from {span}, {n} PA",
                      "es": "xwOBA de {span}, {n} AP"},
    "pnl_h2h":       {"en": "Head to head", "es": "Historial"},
    "pnl_h2h_none":  {"en": "They have not met yet this season.",
                      "es": "Aún no se han enfrentado esta temporada."},
    "pnl_h2h_lead":  {"en": "{team} lead the season series <b>{w}&ndash;{l}</b>",
                      "es": "{team} domina la serie <b>{w}&ndash;{l}</b>"},
    "pnl_h2h_even":  {"en": "The season series is level at <b>{w}&ndash;{l}</b>",
                      "es": "La serie está empatada <b>{w}&ndash;{l}</b>"},
    "pnl_h2h_more":  {"en": "{n} earlier meeting{s} not shown",
                      "es": "{n} enfrentamiento{s} anterior{s} no mostrado{s}"},
    "pnl_h2h_at":    {"en": "at {place}", "es": "en {place}"},
    "pnl_starters":  {"en": "Starters", "es": "Abridores"},
    "pnl_vs_line":   {"en": "{n} start{s} against the {team}: {ip} innings, "
                            "{k} strikeouts ({k9} per nine), {era} ERA",
                      "es": "{n} apertura{s} ante {team}: {ip} entradas, "
                            "{k} ponches ({k9} por nueve), efectividad {era}"},
    "pnl_vs_never":  {"en": "has not faced the {team} in {span}",
                      "es": "no ha enfrentado a {team} en {span}"},
    "pnl_props":     {"en": "Strikeout props",
                      "es": "Props de ponches"},
    "pnl_prop_line": {"en": "strikeouts &middot; ours <b>{ours}</b> &middot; "
                            "line <b>{line}</b> &middot; {prices}",
                      "es": "ponches &middot; nuestro <b>{ours}</b> &middot; "
                            "línea <b>{line}</b> &middot; {prices}"},

    # ---- the matchup verdict, shared by both panels
    # Short forms, for the badge on the row's face. The sentence-length
    # versions above still head the panel, where there is room for them; at
    # 9.5px beside a name they pushed "Cristian Javier" down to "Cristi...".
    "mxb_favourable": {"en": "Favourable", "es": "Favorable"},
    "mxb_tough":      {"en": "Tough", "es": "Difícil"},
    "mxb_neutral":    {"en": "Ordinary", "es": "Normal"},
    "mx_favourable": {"en": "favourable matchup", "es": "duelo favorable"},
    "mx_tough":      {"en": "tough matchup", "es": "duelo difícil"},
    "mx_neutral":    {"en": "ordinary matchup", "es": "duelo normal"},

    # ---- prop card matchup panel
    "mx_open":       {"en": "matchup detail", "es": "detalle del duelo"},
    # ---- the roster panel (PA, K%, AVG, xwOBA), Savant's four columns
    "rs_head":       {"en": "{who} vs the {team} lineup",
                      "es": "{who} ante la alineación de {team}"},
    "rs_pa":         {"en": "PA", "es": "AP"},
    "rs_kpct":       {"en": "K%", "es": "P%"},
    "rs_avg":        {"en": "AVG", "es": "PROM"},
    "rs_xwoba":      {"en": "xwOBA", "es": "xwOBA"},
    "rs_read":       {"en": "Career, against the {n} hitter{s} on today's "
                            "roster he has actually faced.",
                      "es": "De por vida, ante los {n} bateador{s2} del "
                            "róster de hoy que realmente ha enfrentado."},
    "rs_xspan":      {"en": "xwOBA from Statcast, {span}, on {pa} PA.",
                      "es": "xwOBA de Statcast, {span}, sobre {pa} AP."},
    "rs_xnone":      {"en": "No Statcast rows cached for this matchup yet, so "
                            "xwOBA is blank rather than guessed.",
                      "es": "Aún no hay filas de Statcast en caché para este "
                            "duelo, así que xwOBA queda vacío en vez de "
                            "adivinado."},
    "rs_thin":       {"en": "{pa} plate appearances is a small sample. It is "
                            "shown because you would want to see it, not "
                            "because it is evidence.",
                      "es": "{pa} apariciones al plato es una muestra pequeña. "
                            "Se muestra porque uno quiere verlo, no porque "
                            "sea evidencia."},
    "mx_hist":       {"en": "{who} against {team}, {span}",
                      "es": "{who} ante {team}, {span}"},
    "mx_never":      {"en": "{who} has never faced {team}",
                      "es": "{who} nunca ha enfrentado a {team}"},
    "mx_never_v":    {"en": "No starts against them in 2025 or 2026, so there "
                            "is nothing here to read. The projection does not "
                            "use this line either way &mdash; it is context, "
                            "not an input.",
                      "es": "Sin aperturas ante ellos en 2025 ni 2026, así que "
                            "aquí no hay nada que leer. La proyección no usa "
                            "esta línea de todos modos &mdash; es contexto, no "
                            "un insumo."},
    "mx_starts":     {"en": "starts", "es": "aperturas"},
    "mx_innings":    {"en": "innings", "es": "entradas"},
    "mx_k":          {"en": "K", "es": "P"},
    "mx_k9":         {"en": "K per 9", "es": "P por 9"},
    "mx_era":        {"en": "ERA", "es": "EFE"},
    "mx_read":       {"en": "{k9} per nine against them, against {season} all "
                            "season.",
                      "es": "{k9} por nueve ante ellos, contra {season} en la "
                            "temporada."},
    "mx_thin":       {"en": "{n} start{s} is not evidence. It is shown because "
                            "it is the kind of thing you want to see, not "
                            "because it moves the number.",
                      "es": "{n} apertura{s} no es evidencia. Se muestra porque "
                            "es lo que uno quiere ver, no porque mueva el "
                            "número."},
    "mx_how":        {"en": "How {team} strike out",
                      "es": "Cómo se poncha {team}"},
    "mx_vs_r":       {"en": "vs right-handers", "es": "ante derechos"},
    "mx_vs_l":       {"en": "vs left-handers", "es": "ante zurdos"},
    # The table row label and the sentence noun are not the same string:
    # "and 24th against vs right-handers" is what sharing one produces.
    "mx_righties":   {"en": "right-handers", "es": "los derechos"},
    "mx_lefties":    {"en": "left-handers", "es": "los zurdos"},
    "mx_league":     {"en": "league average", "es": "promedio de la liga"},
    "mx_pa":         {"en": "{n} PA", "es": "{n} AP"},
    "mx_applies":    {"en": "{who} throws {hand}, so this is the rate that "
                            "applies to him. {team} rank {overall} against "
                            "everybody",
                      "es": "{who} lanza con la {hand}, así que esta es la tasa "
                            "que aplica. {team} es {overall} ante todos"},
    "mx_and_hand":   {"en": " and {split} against {hand_word}.",
                      "es": " y {split} ante {hand_word}."},
    "mx_same":       {"en": ", the same as against {hand_word} alone.",
                      "es": ", igual que solo ante {hand_word}."},
    "mx_right":      {"en": "right", "es": "derecha"},
    "mx_left":       {"en": "left", "es": "zurda"},
    "mx_delta":      {"en": "{v} points vs league", "es": "{v} puntos vs la liga"},
    "best_at":       {"en": "best at {book}", "es": "mejor en {book}"},
    "fair_is":       {"en": "fair {price}",   "es": "justo {price}"},
    "n_books":       {"en": "{n} books",      "es": "{n} casas"},
    "board_eyebrow": {"en": "{d} · {n} games priced",
                      "es": "{d} · {n} partidos con precio"},

    # ---- play cards
    "posted":       {"en": "Posted {v}",      "es": "Publicada {v}"},
    "play_n_of":    {"en": "Play {i} of {n}", "es": "Jugada {i} de {n}"},
    "stake":        {"en": "Stake",           "es": "Riesgo"},
    "edge_vs_fair": {"en": "Edge vs fair",    "es": "Ventaja vs justo"},
    "fair_price":   {"en": "Fair price",      "es": "Precio justo"},
    "no_plays_t":   {"en": "No plays today",  "es": "Hoy no hay jugadas"},
    "no_plays_h":   {"en": "No qualifying plays", "es": "Ninguna jugada calificó"},
    "no_plays_sub": {"en": "Checked every game on the board",
                     "es": "Se revisó cada juego de la pizarra"},
    "no_plays_body": {
        "en": "Nothing on the board cleared the edge threshold this morning. A card "
              "with no plays is a normal outcome — forcing one is how a good process "
              "turns into a bad month.",
        "es": "Nada en la pizarra superó el umbral de ventaja esta mañana. Un día sin "
              "jugadas es un resultado normal — forzar una es como un buen proceso se "
              "convierte en un mal mes.",
    },
    "all_plays":    {"en": "All plays",       "es": "Todas las jugadas"},

    # ---- tables
    "th_date":   {"en": "Date",   "es": "Fecha"},
    "th_pick":   {"en": "Pick",   "es": "Selección"},
    "th_league": {"en": "League", "es": "Liga"},
    "th_price":  {"en": "Price",  "es": "Precio"},
    "th_edge":   {"en": "Edge",   "es": "Ventaja"},
    "th_clv":    {"en": "CLV",    "es": "CLV"},
    "th_result": {"en": "Result", "es": "Resultado"},
    "th_pl":     {"en": "P/L",    "es": "G/P"},
    "res_win":   {"en": "Win",    "es": "Ganada"},
    "res_loss":  {"en": "Loss",   "es": "Perdida"},
    "res_push":  {"en": "Push",   "es": "Empate"},
    "res_pending": {"en": "Pending", "es": "Pendiente"},
    "no_graded": {
        "en": "No graded plays yet — the first results land the morning after the first card.",
        "es": "Aún no hay jugadas calificadas — los primeros resultados llegan la mañana "
              "siguiente a la primera cartelera.",
    },
    "nothing_yesterday": {"en": "Nothing graded from yesterday yet.",
                          "es": "Aún no hay nada calificado de ayer."},

    # ---- calibration
    "cal_said":    {"en": "We said",       "es": "Dijimos"},
    "cal_games":   {"en": "{n} games",     "es": "{n} juegos"},
    "within_noise": {"en": "within noise", "es": "dentro del ruido"},
    "too_low":     {"en": "we were too low",  "es": "nos quedamos cortos"},
    "too_high":    {"en": "we were too high", "es": "nos pasamos"},
    "cal_empty":   {"en": "Nothing graded yet — this fills in as rated games finish.",
                    "es": "Aún no hay nada calificado — esto se llena conforme terminen "
                          "los juegos evaluados."},
    "said_won":    {"en": "said {a} · won {b}", "es": "dijimos {a} · ganaron {b}"},

    # ---- pitcher board
    "our_projection": {"en": "Our projection", "es": "Nuestra proyección"},
    "posted_line":    {"en": "Posted line",    "es": "Línea publicada"},
    "last_n_starts":  {"en": "Last {n} starts", "es": "Últimas {n} aperturas"},
    "over_line":      {"en": "over {v}",       "es": "sobre {v}"},
    "in_line":        {"en": "in line",        "es": "en línea"},
    "over_the_line":  {"en": "{v} over the line",  "es": "{v} sobre la línea"},
    "under_the_line": {"en": "{v} under the line", "es": "{v} bajo la línea"},
    "off_the_line":   {"en": "&#9888; {v} off the line",
                       "es": "&#9888; {v} fuera de la línea"},
    "rated":          {"en": "Rated",          "es": "Evaluada"},
    "final_k":        {"en": "Final {n} K · {side}", "es": "Final {n} P · {side}"},
    "over":           {"en": "over",           "es": "sobre"},
    "under":          {"en": "under",          "es": "bajo"},
    "season":         {"en": "Season",         "es": "Temporada"},
    "opp_ks":         {"en": "{team} strikeouts", "es": "Ponches de {team}"},
    "per_game":       {"en": "{v} per game",   "es": "{v} por juego"},
    "never_faced":    {"en": "vs {team} · never faced them",
                       "es": "vs {team} · nunca los ha enfrentado"},
    "pitch_empty":    {"en": "No starter had a posted strikeout line today. This board "
                             "fills in whenever prop odds are available.",
                       "es": "Hoy ningún abridor tuvo línea de ponches publicada. Esta "
                             "pizarra se llena cuando hay cuotas de props disponibles."},
    "coin_flip":      {"en": "a coin flip",    "es": "un volado"},
    "better_coin":    {"en": "better than a coin flip", "es": "mejor que un volado"},
    "worse_coin":     {"en": "worse than a coin flip",  "es": "peor que un volado"},
    "pct_right":      {"en": "{v}% right",     "es": "{v}% acertado"},
    "n_starts":       {"en": "{n} start{s}",   "es": "{n} apertura{s}"},

    # ---- footer
    "foot_tagline": {
        "en": "Free pricing boards, rebuilt daily, scored in public. No packages, no premium tier, no DMs.",
        "es": "Pizarras de precios gratis, rehechas a diario, evaluadas en público. Sin paquetes, "
              "sin nivel premium, sin mensajes privados.",
    },
    "foot_boards": {"en": "Boards",       "es": "Pizarras"},
    "foot_trans":  {"en": "Transparency", "es": "Transparencia"},
    "foot_about":  {"en": "About",        "es": "Acerca de"},
    "foot_method": {"en": "Methodology",        "es": "Metodología"},
    "foot_resp":   {"en": "Bet responsibly",    "es": "Apuesta con responsabilidad"},
    "foot_faq":    {"en": "FAQ",                "es": "Preguntas frecuentes"},
    "disclaimer": {
        "en": "<b>21+ only. For entertainment purposes.</b> Craftypicks is not a "
              "sportsbook and does not accept wagers, hold funds, or facilitate betting "
              "of any kind. Nothing here is a recommendation, financial advice or a "
              "guarantee of profit — a price we call good can still lose, and no model "
              "on this site is better than the market by much. Never wager money you "
              "cannot afford to lose. If gambling "
              "stops being fun, call <b>1-800-GAMBLER</b> or text 800GAM to 800177.",
        "es": "<b>Solo para mayores de 21 años. Con fines de entretenimiento.</b> "
              "Craftypicks no es una casa de apuestas: no acepta apuestas, no retiene "
              "fondos ni facilita ningún tipo de juego. Nada de lo aquí publicado es "
              "una recomendación, asesoría financiera ni una garantía de ganancia — un "
              "precio que llamemos bueno igual puede perder, y ningún modelo de este "
              "sitio le gana al mercado por mucho. Nunca apuestes dinero que no puedas "
              "permitirte perder. Si el "
              "juego deja de ser divertido, llama al <b>1-800-GAMBLER</b> o envía 800GAM "
              "al 800177.",
    },
    "foot_copy": {
        "en": "&copy; {year} Craftypicks. Every number is published before the games "
              "and graded exactly as published.",
        "es": "&copy; {year} Craftypicks. Cada número se publica antes de los juegos y "
              "se califica exactamente como se publicó.",
    },
    "fineprint": {"en": "21+ &middot; Entertainment only &middot; Nothing here is for sale",
                  "es": "21+ &middot; Solo entretenimiento &middot; Aquí no se vende nada"},
    "sample_data": {
        "en": "<b>Sample data.</b> This board was generated for testing — no real odds "
              "feed is connected yet. Add your ODDS_API_KEY and run the daily job to "
              "replace it.",
        "es": "<b>Datos de prueba.</b> Esta pizarra se generó para pruebas — todavía "
              "no hay una fuente de cuotas real conectada. Agrega tu ODDS_API_KEY y "
              "ejecuta el trabajo diario para reemplazarla.",
    },
    "not_rated": {"en": "Not yet rated", "es": "Aún sin evaluar"},

    # ---- KPI strips
    "kpi_units":      {"en": "Units won",     "es": "Unidades ganadas"},
    "kpi_units_sub":  {"en": "Flat 1u stake on every play",
                       "es": "Riesgo fijo de 1u en cada jugada"},
    "kpi_roi":        {"en": "ROI",           "es": "ROI"},
    "kpi_roi_home":   {"en": "Across {n} graded plays",
                       "es": "Sobre {n} jugadas calificadas"},
    "kpi_roi_rec":    {"en": "Return on {v}u risked",
                       "es": "Retorno sobre {v}u arriesgadas"},
    "kpi_record":     {"en": "Record",        "es": "Récord"},
    "kpi_record_sub": {"en": "{v}% on decided plays",
                       "es": "{v}% en jugadas decididas"},
    "kpi_losing":     {"en": "Losing months", "es": "Meses perdedores"},
    "kpi_losing_sub": {"en": "We post those too", "es": "Esos también los publicamos"},
    "kpi_clv":        {"en": "Beat the close", "es": "Le gana al cierre"},
    "kpi_clv_sub":    {"en": "On {n} plays with a late line",
                       "es": "En {n} jugadas con línea tardía"},

    # ---- the evidence block: profit vs the closing line
    "kpi_clv_sigma": {"en": "{v}\u03c3 from chance on {n} plays",
                      "es": "{v}\u03c3 del azar en {n} jugadas"},
    "kpi_roi_range": {"en": "consistent with {lo} to {hi}",
                      "es": "compatible con {lo} a {hi}"},
    "ev_by_profit":  {"en": "Graded on profit", "es": "Calificadas por ganancia"},
    "ev_by_close":   {"en": "Measured against the close",
                      "es": "Medidas contra el cierre"},
    "ev_profit_none": {
        "en": "Nothing is graded yet. When it is, this column will still be the "
              "slower of the two — a win rate needs thousands of plays before it "
              "separates a real edge from a warm streak.",
        "es": "Aún no hay nada calificado. Cuando lo haya, esta columna seguirá "
              "siendo la más lenta de las dos.",
    },
    "ev_profit_thin": {
        "en": "{n} graded. Far too few to compute anything honest about — a "
              "record this short is consistent with almost any true edge, "
              "including none.",
        "es": "{n} calificadas. Muy pocas para calcular nada honesto.",
    },
    "ev_profit_losing": {
        "en": "{n} graded, and currently losing. There is no sample size that "
              "turns a negative edge positive, so no target is shown — the "
              "number has to move first.",
        "es": "{n} calificadas, y perdiendo. Ningún tamaño de muestra convierte "
              "una ventaja negativa en positiva.",
    },
    "ev_profit_needs": {
        "en": "{n} graded. At this rate of return it would take roughly "
              "<b>{more} more</b> before the profit alone is 99% unlikely to be "
              "luck. Until then this column is a story, not evidence.",
        "es": "{n} calificadas. A este ritmo harían falta unas <b>{more} más</b> "
              "para que la ganancia por sí sola tenga 99% de no ser suerte.",
    },
    "ev_profit_proven": {
        "en": "{n} graded — enough that the return itself is now unlikely to be "
              "luck at 99% confidence. That took a long time, which is the point.",
        "es": "{n} calificadas — suficientes para que el retorno ya sea poco "
              "probable por suerte con 99% de confianza.",
    },
    "ev_clv_none": {
        "en": "No play has a recorded closing line yet. This is the column that "
              "will mean something first.",
        "es": "Ninguna jugada tiene línea de cierre registrada todavía.",
    },
    "ev_clv_early": {
        "en": "{n} plays measured against the number the market settled on. Not "
              "yet far enough from a coin flip to claim anything — but this is "
              "the figure that gets there in dozens of plays rather than "
              "thousands.",
        "es": "{n} jugadas medidas contra el número final del mercado. Todavía no "
              "lo bastante lejos de un volado para afirmar nada.",
    },
    "ev_clv_strong": {
        "en": "{n} plays measured against the number the market settled on, and "
              "the rate we beat it sits <b>{v} standard deviations</b> from "
              "chance. This is the evidence that arrives first, and the one "
              "worth judging us on.",
        "es": "{n} jugadas medidas contra el número final del mercado, y la tasa "
              "a la que le ganamos está a <b>{v} desviaciones estándar</b> del azar.",
    },
    "ev_approx": {
        "en": "Under 30 graded plays the interval above is a normal "
              "approximation applied to a distinctly non-normal thing — a single "
              "play either loses its stake or wins it times the price. Treat the "
              "range as indicative until the sample grows.",
        "es": "Con menos de 30 jugadas calificadas el intervalo de arriba es una "
              "aproximación normal aplicada a algo que no lo es.",
    },

    # ---- tables, continued
    "no_graded_short": {"en": "No graded plays yet.",
                        "es": "Aún no hay jugadas calificadas."},
    "nothing_posted":  {"en": "Nothing posted yet.", "es": "Aún no se ha publicado nada."},
    "src_value":       {"en": "Price scanner",  "es": "Escáner de precios"},
    "src_screen":      {"en": "Strikeout screens", "es": "Filtros de ponches"},

    # ---- month chart
    "chart_empty": {
        "en": "The monthly chart fills in once the first month of plays is graded.",
        "es": "El gráfico mensual se llena en cuanto se califique el primer mes de jugadas.",
    },
    "chart_alt":   {"en": "Monthly units: {v}", "es": "Unidades por mes: {v}"},
    "chart_tip":   {"en": "{month} {year} · {units} · {n} plays",
                    "es": "{month} {year} · {units} · {n} jugadas"},

    # ---- signup
    "signup_btn":   {"en": "Send me the plays", "es": "Envíame las jugadas"},
    "signup_aria":  {"en": "Email address",     "es": "Correo electrónico"},
    "signup_title": {"en": "Newsletter signup", "es": "Suscripción al boletín"},

    # ---- screen rule labels (the methodology page renders from config)
    "sl_min_pitcher_k_pct":  {"en": "Pitcher season K%",
                              "es": "K% del lanzador en la temporada"},
    "sl_min_vs_pa":          {"en": "Career PA vs this roster",
                              "es": "Turnos de por vida vs esta alineación"},
    "sl_min_vs_k_pct":       {"en": "K% vs this roster",
                              "es": "K% vs esta alineación"},
    "sl_max_vs_avg":         {"en": "Batting average vs this roster",
                              "es": "Promedio de bateo vs esta alineación"},
    "sl_max_vs_woba":        {"en": "wOBA vs this roster",
                              "es": "wOBA vs esta alineación"},
    "sl_min_opp_k_per_game": {"en": "Opponent strikeouts per game",
                              "es": "Ponches del rival por juego"},
    "sl_line_min":           {"en": "Lowest strikeout line allowed",
                              "es": "Línea de ponches más baja permitida"},
    "sl_line_max":           {"en": "Highest strikeout line allowed",
                              "es": "Línea de ponches más alta permitida"},
    "sl_worst_juice":        {"en": "Price", "es": "Precio"},
    "sl_min_k_per_9":        {"en": "Season K/9", "es": "K/9 en la temporada"},
    "sl_max_bets_per_day":   {"en": "Plays per day from this screen",
                              "es": "Jugadas por día de este filtro"},
    "sl_max_line":           {"en": "Any line at or above this",
                              "es": "Cualquier línea igual o mayor a esta"},
    "sl_banned_line":        {"en": "This exact line", "es": "Esta línea exacta"},
    "cmp_at_least": {"en": "at least",     "es": "al menos"},
    "cmp_under":    {"en": "under",        "es": "menos de"},
    "cmp_no_worse": {"en": "no worse than", "es": "no peor que"},
    "cmp_at_most":  {"en": "at most",      "es": "como máximo"},
    "cmp_never":    {"en": "never bet",    "es": "nunca se apuesta"},
    "rule_nolimit": {"en": "no limit",     "es": "sin límite"},
    "rule_off":     {"en": "off",          "es": "apagado"},
    "screen_missing": {"en": "Screen configuration not loaded.",
                       "es": "No se cargó la configuración de los filtros."},

    # ---- break-even table
    "be_edge":   {"en": "needs a real edge",      "es": "necesita ventaja real"},
    "be_even":   {"en": "a coin flip breaks even", "es": "un volado sale a mano"},
    "be_profit": {"en": "a coin flip profits",    "es": "un volado gana"},

    # ---- Brier line
    "brier_empty": {
        "en": "No rated game has finished yet. Once they start grading, this line "
              "reports how far off our probabilities were.",
        "es": "Aún no ha terminado ningún juego evaluado. Cuando empiecen a "
              "calificarse, esta línea reporta qué tan lejos estuvieron nuestras "
              "probabilidades.",
    },
    "brier_main": {
        "en": "Across {n} graded ratings our Brier score is <b style=\"color:var(--txt)\">{v}</b>. "
              "Always saying 50% scores 0.250, so lower than that is the minimum bar "
              "for being worth reading.",
        "es": "Sobre {n} evaluaciones calificadas nuestro puntaje Brier es "
              "<b style=\"color:var(--txt)\">{v}</b>. Decir siempre 50% saca 0.250, así que "
              "estar por debajo de eso es el mínimo para que valga la pena leerse.",
    },
    "brier_market": {
        "en": " The market scored <b style=\"color:var(--txt)\">{v}</b> on the same {n} games "
              "— its own vig-free number taken at the moment we rated the game, not the "
              "closing price — so we are {rel} it. Being worse is the expected outcome "
              "and we publish it either way.",
        "es": " El mercado sacó <b style=\"color:var(--txt)\">{v}</b> en esos mismos {n} juegos "
              "— su propio número sin vigorish tomado en el momento en que evaluamos el "
              "juego, no el precio de cierre — así que estamos {rel} él. Estar peor es el "
              "resultado esperado y lo publicamos de todos modos.",
    },
    "rel_better": {"en": "better than", "es": "por encima de"},
    "rel_worse":  {"en": "worse than",  "es": "por debajo de"},
    "rel_level":  {"en": "level with",  "es": "a la par de"},

    # ---- pitcher board, continued
    "no_starts":  {"en": "No starts logged yet this season.",
                   "es": "Aún no hay aperturas registradas esta temporada."},
    "pb_tip":     {"en": "{when} vs {opp} — {k} K in {ip} IP",
                   "es": "{when} vs {opp} — {k} P en {ip} EL"},
    "pb_flagtip": {"en": "Further from the posted number than the market can plausibly "
                         "be wrong — treated as our error",
                   "es": "Más lejos del número publicado de lo que el mercado puede "
                         "plausiblemente equivocarse — lo tratamos como error nuestro"},
    "pb_rank":    {"en": "{r}{ord} of {n}", "es": "{r}º de {n}"},
    "l5":         {"en": "L5", "es": "Ú5"},
    "pb_empty":   {"en": "Nothing graded yet &mdash; this fills in as rated starts finish.",
                   "es": "Aún no hay nada calificado &mdash; esto se llena conforme "
                         "terminen las aperturas evaluadas."},
    "pa_empty": {
        "en": "Nothing graded yet. Once these starts finish, this line reports how far "
              "off the projections were &mdash; and how that compares to simply reading "
              "the posted number.",
        "es": "Aún no hay nada calificado. Cuando terminen estas aperturas, esta línea "
              "reporta qué tan lejos estuvieron las proyecciones &mdash; y cómo se "
              "compara eso con simplemente leer el número publicado.",
    },
    # The noun is a separate key rather than a {s} suffix: Spanish drops the
    # accent when "proyección" becomes "proyecciones", so an appended plural
    # would spell it wrong.
    "pa_noun_one":  {"en": "graded projection",  "es": "proyección calificada"},
    "pa_noun_many": {"en": "graded projections", "es": "proyecciones calificadas"},
    "pa_main": {
        "en": "Across {n} {noun} the average miss is "
              "<b style=\"color:var(--txt)\">{mae}</b> strikeouts. Taking the posted line at "
              "face value missed by <b style=\"color:var(--txt)\">{lmae}</b>.",
        "es": "Sobre {n} {noun} el error promedio es de "
              "<b style=\"color:var(--txt)\">{mae}</b> ponches. Tomar la línea publicada tal "
              "cual falló por <b style=\"color:var(--txt)\">{lmae}</b>.",
    },
    "pa_closer": {
        "en": " We are closer than the line, which after a few hundred starts would be "
              "worth something. It is far too early to mean anything.",
        "es": " Estamos más cerca que la línea, lo que después de unos cientos de "
              "aperturas valdría algo. Es demasiado pronto para que signifique nada.",
    },
    "pa_line_closer": {
        "en": " The line is closer than we are, which is the expected result and is "
              "published either way.",
        "es": " La línea está más cerca que nosotros, que es el resultado esperado y se "
              "publica de todos modos.",
    },
    "pa_called": {
        "en": " Of the {n} starters we actually leaned on, {v}% landed on the side we "
              "called &mdash; 50% is a coin flip.",
        "es": " De los {n} abridores en los que de verdad nos inclinamos, {v}% cayó del "
              "lado que dijimos &mdash; 50% es un volado.",
    },
    "bucket_tip": {"en": "{a} of {b} landed on our side",
                   "es": "{a} de {b} cayeron de nuestro lado"},
    # ---- the "vs this opponent" line under a starter
    "gs":        {"en": "GS", "es": "AP"},   # games started / aperturas
    "vs_body":   {"en": "vs {team} &middot; {stint}{ip} {ipu} &middot; {era} {erau}",
                  "es": "vs {team} &middot; {stint}{ip} {ipu} &middot; {era} {erau}"},
    "vs_thin":   {"en": "thin", "es": "escasa"},
    "vs_tip":    {"en": "{span} — shown as context, not used in the number",
                  "es": "{span} — se muestra como contexto, no entra en el número"},
    "vs_tip_thin": {"en": "{tip}. Too few starts to mean anything.",
                    "es": "{tip}. Muy pocas aperturas para significar algo."},
    "span_career": {"en": "career", "es": "de por vida"},
    "span_season": {"en": "{v} regular season", "es": "temporada regular {v}"},
    "them":        {"en": "them", "es": "ellos"},
    "k_unit":   {"en": "K", "es": "P"},

    # The list board (the pitchers prop page). Labels here are set in mono
    # under 12px, which is the only place the design doc still allows wide
    # tracking -- everything longer than a couple of words is sentence case.
    "pl_ks":        {"en": "strikeouts", "es": "ponches"},
    "pl_line":      {"en": "line", "es": "línea"},
    "pl_settled":   {"en": "settled", "es": "cerrado"},
    "pl_noline":    {"en": "no line", "es": "sin línea"},
    # The hit strip. Labels here are the small mono kind the design doc still
    # allows caps for -- two or three characters each.
    "hr_last":      {"en": "L{n}", "es": "U{n}"},
    "hr_market":    {"en": "market", "es": "mercado"},

    # The NBA boards.
    "nba_empty":    {"en": "No games on the board tonight.",
                     "es": "No hay partidos en el tablero esta noche."},
    "nba_average":  {"en": "His season average", "es": "Su promedio"},
    "nba_count":    {"en": "{n} player{s} rated", "es": "{n} jugador{s} evaluado{s}"},
    "nba_ungraded": {"en": "Nothing graded yet. Every projection on this "
                           "board is scored against what the player actually "
                           "did, and against his season average alone.",
                     "es": "Nada calificado todavía. Cada proyección se mide "
                           "contra lo que el jugador hizo y contra su propio "
                           "promedio."},
    "nba_mae":      {"en": "Across {n} graded projections we miss by "
                           "<b>{v}</b> on average.",
                     "es": "En {n} proyecciones calificadas fallamos por "
                           "<b>{v}</b> en promedio."},
    "nba_beats":    {"en": "The player's season average alone misses by "
                           "{v} \u2014 so the opponent adjustment is earning "
                           "its place, for now.",
                     "es": "El promedio del jugador solo falla por {v}."},
    "nba_loses":    {"en": "The player's season average alone misses by "
                           "{v} \u2014 so the opponent adjustment is costing "
                           "us accuracy, not adding it.",
                     "es": "El promedio del jugador solo falla por {v}."},
    "nba_level":    {"en": "The player's season average alone misses by the "
                           "same {v}. The adjustment is adding nothing.",
                     "es": "El promedio solo falla lo mismo, {v}."},
    "nav_nbapts":   {"en": "Points", "es": "Puntos"},
    "nav_nbaast":   {"en": "Assists", "es": "Asistencias"},
    "nav_nbareb":   {"en": "Rebounds", "es": "Rebotes"},
    "nba_vs":       {"en": "vs {team}: {v} in {n} game{s} "
                           "(best {hi}, worst {lo})",
                     "es": "vs {team}: {v} en {n} partido{s} "
                           "(máx {hi}, mín {lo})"},
    "nba_vs_never": {"en": "Has not faced {team} in two seasons",
                     "es": "No ha enfrentado a {team} en dos temporadas"},
    "nba_pos_g":     {"en": "guards", "es": "bases y escoltas"},
    "nba_pos_f":     {"en": "forwards", "es": "aleros"},
    "nba_pos_c":     {"en": "centres", "es": "pivots"},
    "nba_pos_any":   {"en": "his position", "es": "su posición"},
    # NCAAB Team Stats panel.
    "ts_title": {"en": "Team stats", "es": "Estadísticas de equipo"},
    "ts_stat":  {"en": "Stat", "es": "Estadística"},
    "ts_ats":   {"en": "ATS", "es": "ATS"},
    "ts_h1":    {"en": "1st Half", "es": "1.ª mitad"},
    "ts_giv":   {"en": "Turnovers", "es": "Pérdidas"},
    "ts_tak":   {"en": "Takeaways", "es": "Recuperaciones"},
    "ts_ypp":   {"en": "Yards per Play", "es": "Yardas por jugada"},
    "cf_none":   {"en": "No graded games yet.", "es": "Aún no hay partidos calificados."},
    "cf_graded": {"en": "Graded", "es": "Calificado"},
    "cf_ats":    {"en": "FPI side ATS: {r}", "es": "Lado FPI ATS: {r}"},
    "cf_n":      {"en": "{n} games graded", "es": "{n} partidos calificados"},
    "cf_brier":  {"en": "Brier score {m} (market {k}); lower is better.",
                  "es": "Brier {m} (mercado {k}); menor es mejor."},
    "ts_pts":   {"en": "Points", "es": "Puntos"},
    "ts_opp":   {"en": "Points Against", "es": "Puntos en contra"},
    "ts_fg":    {"en": "Field Goal %", "es": "% de tiros de campo"},
    "ts_reb":   {"en": "Rebounds", "es": "Rebotes"},
    "ts_ast":   {"en": "Assists", "es": "Asistencias"},
    "ts_blk":   {"en": "Blocks", "es": "Tapones"},
    "ts_tpm":   {"en": "3PT Made", "es": "Triples anotados"},
    "ts_stl":   {"en": "Steals", "es": "Robos"},
    # NCAAB System tabs.
    "pc_best": {"en": "Best bet", "es": "Mejor apuesta"},
    "pc_lean": {"en": "Lean", "es": "Inclinación"},
    "cl_caption": {"en": "Tonight's games and our picks, by start time", "es": "Juegos de hoy y nuestros picks, por hora"},
    "cl_time": {"en": "Time (ET)", "es": "Hora (ET)"},
    "cl_game": {"en": "Game \u00b7 power rank", "es": "Juego \u00b7 ranking"},
    "cl_pick": {"en": "Our pick", "es": "Nuestro pick"},
    "cl_at": {"en": "at", "es": "en"},
    "pc_best_s": {"en": "Best", "es": "Mejor"},
    "pc_check_s": {"en": "Check line", "es": "Revisar"},
    "nav_simple": {"en": "Simple", "es": "Simple"},
    "ha_caption": {"en": "Home teams against the spread, this season", "es": "Local vs visitante contra el spread, esta temporada"},
    "ha_caption_away": {"en": "Away teams against the spread, this season", "es": "Visitantes contra el spread, esta temporada"},
    "ha_fav_away": {"en": "Away favorites", "es": "Visitantes favoritos"},
    "ha_dog_away": {"en": "Away underdogs", "es": "Visitantes no favoritos"},
    "ha_note_away": {"en": "Each cell: away covers - home covers, then how often the away team covered. The same games as above, from the road team's side.",
                     "es": "Cada celda: cubrió visitante - cubrió local, y el % del visitante. Los mismos juegos, desde el lado visitante."},
    "ha_spread": {"en": "Spread", "es": "Spread"},
    "ha_all": {"en": "All spreads", "es": "Todos"},
    "ha_fav": {"en": "Home favorites", "es": "Locales favoritos"},
    "ha_dog": {"en": "Home underdogs", "es": "Locales no favoritos"},
    "ha_note": {"en": "Each cell: home covers - away covers, then how often the home team covered. Every final with an ESPN line on a true home court, neutral sites left out. Updated daily.", "es": "Cada final con línea de ESPN en cancha local, sin sedes neutrales. Se actualiza a diario."},
    "ha_pushes": {"en": "{n} pushes not counted.", "es": "{n} empates sin contar."},
    "pl_caption": {"en": "Tonight's games by start time. Open Details for lines and player projections.",
                   "es": "Juegos de hoy por hora. Abre Detalles para líneas y proyecciones."},
    "pl_game": {"en": "Game", "es": "Juego"},
    "pl_line": {"en": "Line", "es": "Línea"},
    "pl_rec": {"en": "Record", "es": "Récord"},
    "pl_ou": {"en": "O/U", "es": "A/B"},
    "mk_lines": {"en": "Game lines", "es": "Líneas"},
    "mk_points": {"en": "Points", "es": "Puntos"},
    "mk_assists": {"en": "Assists", "es": "Asistencias"},
    "mk_rebounds": {"en": "Rebounds", "es": "Rebotes"},
    "mk_count": {"en": "items", "es": "elementos"},
    "mk_market": {"en": "Market", "es": "Mercado"},
    "mk_spread": {"en": "Spread", "es": "Spread"},
    "mk_ml": {"en": "Moneyline", "es": "Moneyline"},
    "mk_total": {"en": "Total", "es": "Total"},
    "mk_lines_note": {"en": "Best price on the board for each side.", "es": "Mejor precio para cada lado."},
    "mk_player": {"en": "Player", "es": "Jugador"},
    "mk_proj": {"en": "Proj", "es": "Proy"},
    "mk_avg": {"en": "Avg", "es": "Prom"},
    "mk_l5": {"en": "Last 5", "es": "Últ. 5"},
    "mk_pos_rank": {"en": "{opp} allows {r}{ord} most of {n}", "es": "{opp} permite {r}.º de {n}"},
    "mk_got": {"en": "Final: {v}", "es": "Final: {v}"},
    "pa_eyebrow": {"en": "Scored in public", "es": "Calificado en público"},
    "pa_head": {"en": "How the player projections have done", "es": "Cómo han ido las proyecciones"},
    "gm_games": {"en": "Games", "es": "Juegos"},
    "gm_projections": {"en": "Projections", "es": "Proyecciones"},
    "gm_key": {"en": "# is the team's power rank. ATS is its record against the spread.", "es": "# es el ranking del equipo. ATS es su récord contra el spread."},
    "sc_head": {"en": "Who covers at a spread?", "es": "¿Quién cubre con ese spread?"},
    "sc_label": {"en": "Pick a spread", "es": "Elige un spread"},
    "sc_under": {"en": "Spread under {x}", "es": "Spread menor de {x}"},
    "sc_over": {"en": "Spread {x} or more", "es": "Spread de {x} o más"},
    "sc_fav": {"en": "Favorites", "es": "Favoritos"},
    "sc_dog": {"en": "Underdogs", "es": "No favoritos"},
    "sc_home": {"en": "Home teams", "es": "Locales"},
    "sc_away": {"en": "Away teams", "es": "Visitantes"},
    "sc_note": {"en": "Covered - didn't, then the cover rate, for every final this season with an ESPN line on a true home court. Pushes left out.",
                "es": "Cubrió - no cubrió y el %, de cada final con línea de ESPN en cancha local. Sin empates."},
    "tc_head": {"en": "Over or under at a total?", "es": "¿Alta o baja con ese total?"},
    "tc_label": {"en": "Pick a total", "es": "Elige un total"},
    "tc_below": {"en": "Total under {x}", "es": "Total menor de {x}"},
    "tc_above": {"en": "Total {x} or more", "es": "Total de {x} o más"},
    "tc_over": {"en": "Overs", "es": "Altas"},
    "tc_under": {"en": "Unders", "es": "Bajas"},
    "tc_note": {"en": "Hit - missed, then the rate, for every final this season with an ESPN total. Pushes left out.",
                "es": "Acertó - falló y el %, de cada final con total de ESPN. Sin empates."},
    "pp_last5": {"en": "Last 5", "es": "Últ. 5"},
    "pp_vs": {"en": "vs {opp}", "es": "vs {opp}"},
    "pp_projected": {"en": "Projected {stat}", "es": "{stat} proyectados"},
    "pp_tonight": {"en": "Tonight", "es": "Hoy"},
    "pp_season": {"en": "Season avg", "es": "Prom. temp."},
    "pp_why": {"en": "{opp} give up {v} {stat} a game to {pos}, {r}{ord} most of {n}.",
               "es": "{opp} permiten {v} {stat} por juego a {pos}, {r}.º de {n}."},
    "pp_why_team": {"en": "{opp} give up {v} a game.", "es": "{opp} permiten {v} por juego."},
    "pp_key": {"en": "Last 5 boxes: green = at or above tonight's projection, yellow = just under, red = well under.",
               "es": "Últimos 5: verde = igual o sobre la proyección, amarillo = cerca, rojo = muy por debajo."},
    "gm_props_pending": {"en": "Player projections for tonight's games are not in yet. They are added each morning.",
                         "es": "Las proyecciones de jugadores de hoy aún no están. Se agregan cada mañana."},
    "mk_pass": {"en": "Passing yards", "es": "Yardas de pase"},
    "mk_rush": {"en": "Rushing yards", "es": "Yardas por tierra"},
    "mk_recv": {"en": "Receiving yards", "es": "Yardas por recepción"},
    "mk_td": {"en": "Anytime touchdown", "es": "Touchdown en cualquier momento"},
    "pp_recent": {"en": "Recent", "es": "Recientes"},
    "pp_week": {"en": "This week", "es": "Esta semana"},
    "pp_chance": {"en": "Chance to score", "es": "Prob. de anotar"},
    "pp_td_game": {"en": "TDs a game", "es": "TD por juego"},
    "pp_tds": {"en": "touchdowns", "es": "touchdowns"},
    "pp_scored": {"en": "Scored", "es": "Anotó"},
    "pp_no_score": {"en": "Did not score", "es": "No anotó"},
    "pp_why_avg": {"en": "{opp} give up {v} {stat} a game; the league average is {avg}.",
                   "es": "{opp} permiten {v} {stat} por juego; el promedio de la liga es {avg}."},
    "pp_key_nfl": {"en": "Recent boxes: green = at or above this week's projection, yellow = just under, red = well under.",
                   "es": "Recientes: verde = igual o sobre la proyección, amarillo = cerca, rojo = muy por debajo."},
    "pp_key_td": {"en": "Recent boxes show touchdowns in each game: green = scored, red = did not.",
                  "es": "Recientes: touchdowns por juego. Verde = anotó, rojo = no anotó."},
    "gm_week": {"en": "This week's other games", "es": "Otros juegos de la semana"},
    "sys_tag": {"en": "System", "es": "Sistema"},
    "sys_site_home_dog": {"en": "Home dog", "es": "Local no favorito"},
    "sys_site_road_dog": {"en": "Road dog", "es": "Visitante no favorito"},
    "sys_site_neutral_dog": {"en": "Neutral dog", "es": "No favorito neutral"},
    "sys_site_home_fav": {"en": "Home fav", "es": "Local favorito"},
    "sys_site_road_fav": {"en": "Road fav", "es": "Visitante favorito"},
    "sys_site_neutral_fav": {"en": "Neutral fav", "es": "Favorito neutral"},
    "sys_rate_open": {"en": "Win rate for this play, {when}", "es": "Porcentaje de acierto de esta jugada, {when}"},
    "sys_rate_done": {"en": "Wins {p}% of the time ({r}, {when})", "es": "Gana el {p}% de las veces ({r}, {when})"},
    "sys_tile": {"en": "System plays", "es": "Jugadas del sistema"},
    "sys_all": {"en": "All games", "es": "Todos"},
    "sys_only": {"en": "System plays", "es": "Sistema"},
    "sys_small": {"en": "Small underdog", "es": "No favorito por poco"},
    "sys_defense": {"en": "Better defense", "es": "Mejor defensa"},
    "sys_road": {"en": "Road underdog", "es": "No favorito visitante"},
    "sys_favbottom": {"en": "Favorite vs bottom team", "es": "Favorito vs equipo de abajo"},
    "sysf_rule_small": {"en": "<b>Small underdog:</b> the underdog getting 7 points or fewer on a true home field, with the teams within 19 spots in FPI.",
                        "es": "<b>No favorito por poco:</b> recibe 7 puntos o menos en casa, con los equipos a menos de 19 puestos en FPI."},
    "sysf_rule_defense": {"en": "<b>Better defense:</b> the underdog is the better defense, from points allowed, yards per play allowed and takeaways.",
                          "es": "<b>Mejor defensa:</b> el no favorito defiende mejor (puntos y yardas por jugada permitidos, robos de balón)."},
    "sysf_rule_road": {"en": "<b>Road underdog:</b> the away team getting 7.5 to 10.5 points at the home team's field.",
                       "es": "<b>No favorito visitante:</b> el visitante recibe de 7.5 a 10.5 puntos."},
    "sysf_rule_fav": {"en": "<b>Favorite vs bottom team:</b> a team ranked 113th or better in FPI, favored by less than 10, against a team ranked worse. This takes the favorite over the underdog rules, at any rank gap.",
                      "es": "<b>Favorito vs equipo de abajo:</b> un equipo entre los 113 primeros de FPI, favorito por menos de 10, contra uno peor. Toma al favorito por encima de las reglas del no favorito."},
    "sysf_rule_gap": {"en": "<b>Skip mismatches:</b> no underdog play when the teams are 38 or more spots apart in FPI.",
                      "es": "<b>Sin desigualdades:</b> no hay jugada del no favorito si están a 38 puestos o más en FPI."},
    "sysf_rule_wait": {"en": "<b>Wait for stats:</b> the underdog rules start once both teams have played 3 games.",
                       "es": "<b>Esperar datos:</b> las reglas del no favorito empiezan cuando ambos equipos han jugado 3 partidos."},
    "sysf_note": {"en": "The basketball System's rules, scaled to football's 136 FBS teams. The backtest is every game with a line from Aug 29 to Nov 19, graded on today's FPI ranks, so it is the best case. The live column counts only games from the start date on. 52.4% breaks even at -110.",
                  "es": "Las reglas del sistema de baloncesto, adaptadas a los 136 equipos FBS. La prueba usa todos los partidos con línea del 29 ago al 19 nov con el FPI de hoy, así que es el mejor caso. La columna en vivo cuenta solo desde la fecha de inicio. 52.4% es el punto de equilibrio a -110."},
    "sys_head": {"en": "The System", "es": "El sistema"},
    "sys_caption": {"en": "System record", "es": "Récord del sistema"},
    "sys_plays": {"en": "Plays", "es": "Jugadas"},
    "sys_live": {"en": "Since {d}", "es": "Desde {d}"},
    "sys_backtest": {"en": "Backtest", "es": "Prueba"},
    "sys_spread_plays": {"en": "Spread plays", "es": "Spread"},
    "sys_total_plays": {"en": "Under plays", "es": "Bajas"},
    "sys_bigdog": {"en": "Big underdog, better defense", "es": "No favorito por mucho, mejor defensa"},
    "sys_roadfav": {"en": "Road favorite, close in rank", "es": "Favorito visitante, ranking parejo"},
    "sys_softfav": {"en": "Big underdog vs a mid-ranked favorite", "es": "No favorito por mucho vs favorito de ranking medio"},
    "sys_rateddog": {"en": "Better-ranked road underdog", "es": "No favorito visitante con mejor ranking"},
    "sys_inside": {"en": "Strong-inside home favorite", "es": "Local favorito fuerte por dentro"},
    "sys_rate_since2021": {"en": "since 2021", "es": "desde 2021"},
    "sys_under": {"en": "Under {t}", "es": "Baja {t}"},
    "sys_favtt": {"en": "{team} team total Under {t}", "es": "{team} total del equipo Baja {t}"},
    "sys_favtt_why": {"en": "Favorite in a System under game", "es": "Favorito en un partido de baja del sistema"},
    "sys_favtt_plays": {"en": "Favorite team total under", "es": "Baja del total del favorito"},
    "sys_under_why": {"en": "Both teams defend shots poorly", "es": "Ambos defienden mal los tiros"},
    "sys_hit": {"en": "Hit", "es": "Acertó"},
    "sys_miss": {"en": "Missed", "es": "Falló"},
    "sys_rate_since2020": {"en": "since 2020", "es": "desde 2020"},
    "sys_rule_bigdog": {"en": "<b>Big underdog, better defense:</b> the underdog getting 10 or more points, when it allows fewer points per game than the favorite, or has more steals and forces more turnovers.",
                        "es": "<b>No favorito por mucho, mejor defensa:</b> recibe 10 puntos o más y permite menos puntos por partido que el favorito, o tiene más robos y fuerza más pérdidas."},
    "sys_rule_roadfav": {"en": "<b>Road favorite, close in rank:</b> the away team favored by less than 10 in a conference game, with the teams within 25 spots in the power rank. Added Nov 25, 2026, and the least certain rule: its 25-spot cutoff was picked after seeing 2025-26, so that season is not a clean check for it.",
                         "es": "<b>Favorito visitante, ranking parejo:</b> el visitante favorito por menos de 10 en un partido de conferencia, con los equipos a menos de 25 puestos en el ranking. Añadida el 25 nov 2026, y la menos segura: el corte de 25 puestos se eligió tras ver 2025-26, así que esa temporada no la comprueba limpiamente."},
    "sys_rule_favtt": {"en": "<b>Favorite team total under:</b> in an under game with a spread under 10 and a total of 140 to 169.5, the favorite's team total under, at total/2 + spread/2. It wins and loses with the under, so it is not a separate edge, and books may post a point either side of that number. Added Nov 26, 2026.",
                       "es": "<b>Baja del total del favorito:</b> en un partido de baja con diferencia menor de 10 y total de 140 a 169.5, la baja del total del favorito, en total/2 + diferencia/2. Gana y pierde con la baja, así que no es una ventaja aparte, y las casas pueden poner un punto más o menos. Añadida el 26 nov 2026."},
    "sys_rule_softfav": {"en": "<b>Big underdog vs a mid-ranked favorite:</b> the underdog getting 20 to 24.5 points when the favorite is ranked 70th or worse in the power rank. A mid-ranked team rarely wins by 20 or more. Backtested from 2021-22 on (the 2020-21 COVID season left out); its cutoffs were picked after looking at the data. Added Dec 1, 2026.",
                         "es": "<b>No favorito por mucho vs favorito de ranking medio:</b> el no favorito recibe de 20 a 24.5 puntos cuando el favorito está del puesto 70 hacia abajo en el ranking. Un equipo de ranking medio rara vez gana por 20 o más. Probada desde 2021-22 (sin la temporada COVID 2020-21); sus cortes se eligieron tras ver los datos. Añadida el 1 dic 2026."},
    "sys_rule_rateddog": {"en": "<b>Better-ranked road underdog:</b> the away team getting less than 10 points when it is ranked 101st to 200th in the power rank and at least 75 spots above the home favorite. The books favor a much weaker home team, and the rating is right more often. Backtested from 2021-22 on (the 2020-21 COVID season left out); found by slicing the data after looking. Added Dec 2, 2026.",
                          "es": "<b>No favorito visitante con mejor ranking:</b> el visitante recibe menos de 10 puntos cuando está entre los puestos 101 y 200 del ranking y al menos 75 puestos por encima del local favorito. Las casas favorecen a un local mucho más débil, y el ranking acierta más a menudo. Probada desde 2021-22 (sin la temporada COVID 2020-21); hallada al dividir los datos tras verlos. Añadida el 2 dic 2026."},
    "sys_rule_inside": {"en": "<b>Strong-inside home favorite:</b> the home team favored by less than 10 when it is in the top 25% in rebounding and in paint defense (fewest points in the paint allowed), against a team in the top 25% in field goal % and three-point %. Size and interior defense beat a good shooting team at home. Backtested from 2021-22 on (the 2020-21 COVID season left out); a mix of two outside systems. The underdog rules take the game when both fire. Added Dec 4, 2026.",
                        "es": "<b>Local favorito fuerte por dentro:</b> el local favorito por menos de 10 cuando está en el 25% superior en rebotes y en defensa de la pintura (menos puntos en la pintura permitidos), contra un equipo en el 25% superior en tiros de campo y triples. Probada desde 2021-22 (sin la temporada COVID 2020-21); mezcla de dos sistemas externos. Las reglas de no favorito tienen prioridad. Añadida el 4 dic 2026."},
    "sys_rule_under": {"en": "<b>Under, poor shooting defenses:</b> the under in a non-conference game when both teams allow above-average shooting (effective FG% and 3PT%).",
                       "es": "<b>Baja, malas defensas de tiro:</b> la baja en un partido fuera de conferencia cuando ambos permiten tiro por encima de la media (eFG% y triples)."},
    "sys_note": {"en": "Each rule was chosen on every Division I game with a closing line from 2020-21 to 2024-25, using only stats from before each game, and then checked on 2025-26, which chose nothing. The backtest column is all six seasons. The live column counts games from the start date on. 52.4% breaks even at -110.",
                 "es": "Cada regla se eligió con todos los partidos de División I con línea de cierre de 2020-21 a 2024-25, usando solo datos previos a cada partido, y se comprobó en 2025-26. La columna de la prueba son las seis temporadas. La columna en vivo cuenta desde la fecha de inicio. 52.4% es el punto de equilibrio a -110."},
    "nav_today": {"en": "Today", "es": "Hoy"},
    "nav_history": {"en": "History", "es": "Historial"},
    "hc_empty": {"en": "No saved days yet. Each day's board is saved from now on.", "es": "Aún no hay días guardados."},
    "hc_days": {"en": "Sunday,Monday,Tuesday,Wednesday,Thursday,Friday,Saturday", "es": "Domingo,Lunes,Martes,Miércoles,Jueves,Viernes,Sábado"},
    "hc_months": {"en": "January,February,March,April,May,June,July,August,September,October,November,December",
                  "es": "Enero,Febrero,Marzo,Abril,Mayo,Junio,Julio,Agosto,Septiembre,Octubre,Noviembre,Diciembre"},
    "hc_total": {"en": "Best bets + Leans, all saved days:", "es": "Mejores + inclinaciones, todos los días:"},
    "hc_day_total": {"en": "Best bets + Leans this day:", "es": "Mejores + inclinaciones este día:"},
    "hc_note": {"en": "Each day shows the record of that day's Best bets and Leans. Tap a day to see every game, our pick and the result.",
                "es": "Cada día muestra el récord de sus mejores e inclinaciones. Toca un día para ver todos los juegos."},
    "hc_calendar": {"en": "Calendar", "es": "Calendario"},
    "hc_days_nav": {"en": "Other days", "es": "Otros días"},
    "hc_caption": {"en": "That day's games, our picks and results", "es": "Juegos de ese día, picks y resultados"},
    "pc_spread": {"en": "Spread {r}", "es": "Spread {r}"},
    "pc_no_line": {"en": "No line", "es": "Sin línea"},
    "pc_games": {"en": "games", "es": "juegos"},
    "pc_g_best": {"en": "{n} best", "es": "{n} mejor"},
    "pc_g_lean": {"en": "{n} lean", "es": "{n} incl."},
    "pc_g_check": {"en": "{n} check", "es": "{n} revisar"},
    "pc_check": {"en": "Check the line", "es": "Revisa la línea"},
    "pc_check_note": {"en": "Our rating is {raw} pts off the market on a {sp}-pt spread. That usually means the rating is missing something (injuries, lineup news). Check before betting.",
                      "es": "Nuestra calificación está a {raw} pts del mercado con un spread de {sp}. Suele significar que le falta algo (lesiones, alineación). Revisa antes de apostar."},
    "pc_tile_check": {"en": "Check the line", "es": "Revisar"},
    "pc_pass": {"en": "Pass \u00b7 small edge", "es": "Pasar \u00b7 poca ventaja"},
    "pc_none": {"en": "No pick", "es": "Sin pick"},
    "pc_no_pick_sub": {"en": "Not rated yet", "es": "Aún sin calificar"},
    "pc_to_cover": {"en": "to cover", "es": "cubre"},
    "pc_edge": {"en": "Edge", "es": "Ventaja"},
    "pc_line": {"en": "Line", "es": "Línea"},
    "pc_proj": {"en": "Proj", "es": "Proy"},
    "pc_total": {"en": "Total", "es": "Total"},
    "pc_details": {"en": "Details \u25be", "es": "Detalles \u25be"},
    "pc_hide": {"en": "Hide details \u25b4", "es": "Ocultar \u25b4"},
    "pc_today": {"en": "today", "es": "hoy"},
    "pc_record": {"en": "record", "es": "récord"},
    "pc_tile_best": {"en": "Best bets", "es": "Mejores"},
    "pc_tile_lean": {"en": "Leans", "es": "Inclinaciones"},
    "pc_tile_pass": {"en": "Passes", "es": "Pasar"},
    "pc_show": {"en": "Show", "es": "Mostrar"},
    "pc_only_best": {"en": "Best bets only", "es": "Solo mejores"},
    "pc_all": {"en": "All picks", "es": "Todos"},
    "nav_sports":    {"en": "Sports", "es": "Deportes"},
    "nav_ncaab_sys": {"en": "System", "es": "Sistema"},
    "nav_ncaab_1h":  {"en": "1st Half", "es": "1.ª mitad"},
    "sys_1h":        {"en": "1H", "es": "1M"},
    "sys_est":       {"en": "est.", "es": "est."},
    "sys_checks":    {"en": "Checks passed", "es": "Reglas cumplidas"},
    "sys_of":        {"en": "of {n}", "es": "de {n}"},
    "sys_none":      {"en": "No games pass 4 checks today.",
                      "es": "Ningún partido cumple 4 reglas hoy."},
    "sys_no_record": {"en": "No graded plays yet.",
                      "es": "Aún no hay jugadas calificadas."},
    "sys_units":     {"en": "units", "es": "unidades"},
    "sys_pending":   {"en": "{n} pending", "es": "{n} pendientes"},
    "sys_by_check":  {"en": "Record when each check passed",
                      "es": "Récord cuando cada regla se cumplió"},
    "sys_unders":    {"en": "Tournament game: over 65% of last March's games went under.",
                      "es": "Partido de torneo: más del 65% de los partidos del pasado marzo fueron under."},
    "sys_count":     {"en": "{n} play{s}", "es": "{n} jugada{s}"},
    "ck_pass":       {"en": "Passed", "es": "Cumple"},
    "ck_fail":       {"en": "Failed", "es": "No cumple"},
    "ck_na":         {"en": "Not enough data", "es": "Faltan datos"},
    "ck_thin":       {"en": "not enough games yet", "es": "aún pocos partidos"},
    "ck_reb":        {"en": "Rebounding", "es": "Rebotes"},
    "ck_reb_d":      {"en": "{a} vs {b} boards a game",
                      "es": "{a} vs {b} rebotes por partido"},
    "ck_ats_away":   {"en": "Covers on the road", "es": "Cubre de visitante"},
    "ck_ats_home":   {"en": "Covers at home", "es": "Cubre de local"},
    "ck_ats_any":    {"en": "Home/road covers", "es": "Cubre local/visitante"},
    "ck_ats_d":      {"en": "{w}-{l} ATS", "es": "{w}-{l} ATS"},
    "ck_bpi":        {"en": "BPI vs the spread", "es": "BPI vs el spread"},
    "ck_bpi_d":      {"en": "BPI #{a} vs #{b}, getting {g}",
                      "es": "BPI #{a} vs #{b}, recibe {g}"},
    "ck_bpi_small":  {"en": "spread under 10", "es": "spread menor de 10"},
    "ck_bpi_none":   {"en": "no BPI rank", "es": "sin ranking BPI"},
    "ck_h2h":        {"en": "Head to head", "es": "Enfrentamientos"},
    "ck_h2h_d":      {"en": "won {w} of last {n}", "es": "ganó {w} de los últimos {n}"},
    "ck_h2h_few":    {"en": "{n} meeting(s) on file", "es": "{n} enfrentamiento(s) registrados"},
    "ck_depth":      {"en": "Scoring depth", "es": "Reparto de puntos"},
    "ck_depth_d":    {"en": "{a} players at 14+ vs {b}",
                      "es": "{a} jugadores con 14+ vs {b}"},
    "ck_form_away":  {"en": "Road form", "es": "Forma de visitante"},
    "ck_form_home":  {"en": "Home form", "es": "Forma de local"},
    "ck_form_any":   {"en": "Home/road form", "es": "Forma local/visitante"},
    "ck_form_d":     {"en": "{w}-{l} last {n}", "es": "{w}-{l} últimos {n}"},
    "ck_def":        {"en": "Turnover margin", "es": "Margen de pérdidas"},
    "ck_def_d":      {"en": "{a} vs {b} a game", "es": "{a} vs {b} por partido"},
    "ck_scorer":     {"en": "Tournament scorer", "es": "Anotador de torneo"},
    "ck_scorer_d":   {"en": "{v} ppg, top 25", "es": "{v} ppp, top 25"},
    # Singular, title-case: these go on the chip beside a player's name,
    # not into the "MEM allows to forwards" sentence above.
    "pos_one_g":     {"en": "Guard", "es": "Guardia"},
    "pos_one_f":     {"en": "Forward", "es": "Alero"},
    "pos_one_c":     {"en": "Centre", "es": "Pivot"},
    "nba_pos_allows": {"en": "{opp} allows to {pos}",
                       "es": "{opp} permite a {pos}"},
    "nba_pos_league": {"en": "League average to that position",
                       "es": "Promedio de la liga a esa posición"},
    "nba_pos_rank":  {"en": " &middot; {r}{ord} most of {n}",
                      "es": " &middot; {r}.\u00ba de {n}"},
    "nba_cold":     {"en": "Running entirely on last season until this one "
                           "has games behind it.",
                     "es": "Basado en la temporada pasada hasta que esta "
                           "tenga partidos."},

    # The calibration section, now that every league board can carry one.
    "cal_eyebrow":  {"en": "The scoreboard for the numbers",
                     "es": "El marcador de los números"},
    "cal_head":     {"en": "Are we calibrated?", "es": "¿Estamos calibrados?"},
    "cal_lead":     {"en": "When we say a team wins 60% of the time, does it? "
                           "Every rated game on this board counts &mdash; not "
                           "just the ones we bet.",
                     "es": "Cuando decimos que un equipo gana el 60% de las "
                           "veces, ¿ocurre? Cuenta cada partido evaluado de "
                           "este tablero, no solo los que jugamos."},
    "cal_said":     {"en": "what we said", "es": "lo que dijimos"},
    "cal_happened": {"en": "what actually happened", "es": "lo que pasó"},
    "cal_band":     {"en": "the range chance alone explains",
                     "es": "el rango que explica el azar"},

    # The batter boards say which they are showing. Two facts, not one
    # apology: before lineups post the board rates a club's regulars, and
    # after they post it rates the nine men in them. The page said the first
    # of those all day, including the evening when it was no longer true.
    "lu_regulars":  {"en": "Club regulars &mdash; lineups post about two "
                           "hours before first pitch, and this page is "
                           "rebuilt when they do.",
                     "es": "Regulares del equipo &mdash; las alineaciones se "
                           "publican unas dos horas antes del primer "
                           "lanzamiento y esta página se reconstruye "
                           "entonces."},
    "lu_posted":    {"en": "Tonight's posted lineups, for {n} of {of} clubs.",
                     "es": "Alineaciones publicadas de hoy, en {n} de {of} "
                           "equipos."},
    "lu_mixed":     {"en": "Posted lineups where they are out ({n} of {of} "
                           "clubs); club regulars elsewhere.",
                     "es": "Alineaciones publicadas donde ya salieron ({n} de "
                           "{of}); regulares del equipo en el resto."},

    # Rows of the two-starter comparison on an MLB game card.
    "sp_tonight":   {"en": "Tonight's strikeouts", "es": "Ponches de hoy"},
    "sp_projk":     {"en": "Our projection", "es": "Nuestra proyección"},
    "sp_line":      {"en": "Posted line", "es": "Línea publicada"},
    "sp_oppk":      {"en": "Opp K/game", "es": "Ponches/juego rival"},
    "sp_matchup":   {"en": "Matchup", "es": "Duelo"},
    "pl_all":       {"en": "All {n}", "es": "Todos ({n})"},
    "pl_edgesonly": {"en": "Edges only", "es": "Solo ventajas"},
    "pb_flag":      {"en": "Check", "es": "Revisar"},
    "bh_props":     {"en": "{n} props", "es": "{n} apuestas"},
    "bh_games":     {"en": "{n} games", "es": "{n} partidos"},
    "bh_edges":     {"en": "edges", "es": "ventajas"},
    "k_rate":   {"en": "{v}% K", "es": "{v}% P"},
    # Projection-accuracy buckets. The scripts store an id so the label can be
    # written here instead of being frozen into the data file in one language.
    "bk_half":     {"en": "within half a strikeout", "es": "dentro de medio ponche"},
    "bk_half_one": {"en": "half to one",   "es": "de medio a uno"},
    "bk_one_two":  {"en": "one to two",    "es": "de uno a dos"},
    "bk_two_plus": {"en": "more than two", "es": "más de dos"},
    "cal_tip": {"en": "We said {a}% &middot; they won {b}%",
                "es": "Dijimos {a}% &middot; ganaron {b}%"},

    # ---- build-time page copy
    "caps_off": {
        "en": "These caps are currently switched off. Every one of them &mdash; the "
              "ceiling on high numbers, the ban on 4.5 lines, and the limit on how much "
              "juice is acceptable &mdash; has been lifted, so a play is judged on the "
              "screen conditions alone. That widens the pool considerably and removes "
              "protections that were there for a reason; the track record will show "
              "whether lifting them was right.",
        "es": "Estos topes están apagados por ahora. Todos ellos &mdash; el techo para "
              "números altos, la prohibición de las líneas de 4.5 y el límite de "
              "vigorish aceptable &mdash; fueron levantados, así que una jugada se juzga "
              "solo por las condiciones del filtro. Eso amplía bastante el universo y "
              "quita protecciones que estaban ahí por una razón; el historial dirá si "
              "levantarlas fue lo correcto.",
    },
    "caps_active": {
        "en": "Checked before any screen runs, and a play violating one is rejected no "
              "matter how good the spot looks: {v}.",
        "es": "Se revisan antes de que corra cualquier filtro, y una jugada que viole "
              "alguno se rechaza por buena que se vea la situación: {v}.",
    },
    "cap_max_line":    {"en": "nothing at or above a {v} line",
                        "es": "nada en una línea de {v} o más"},
    "cap_banned_line": {"en": "no {v} lines at all", "es": "ninguna línea de {v}"},
    "cap_worst_juice": {"en": "no price worse than {v}",
                        "es": "ningún precio peor que {v}"},
    "price_note": {
        "en": "There is no price requirement on this screen. Selecting a matchup and "
              "judging a price are separate questions, and a rule that demanded plus "
              "money was answering the second one with a coin-flip heuristic &mdash; a "
              "good spot at &minus;115 was rejected while a bad one at +105 was not. "
              "Every screen play still gets its edge measured against the vig-free "
              "consensus and its closing line recorded, which is the honest version of "
              "that check.",
        "es": "Este filtro no exige nada del precio. Escoger un enfrentamiento y juzgar "
              "un precio son preguntas distintas, y una regla que exigía dinero positivo "
              "respondía la segunda con una heurística de volado &mdash; una buena "
              "situación a &minus;115 se rechazaba y una mala a +105 no. A toda jugada de "
              "filtro se le sigue midiendo la ventaja contra el consenso sin vigorish y "
              "se le registra la línea de cierre, que es la versión honesta de esa "
              "revisión.",
    },
    "count_line_card": {
        "en": "{n} play{s} on the card. Posted at {time}, with the price and book that "
              "was available at that moment. Every one gets graded here tomorrow morning.",
        "es": "{n} jugada{s} en la cartelera. Publicada{s} a las {time}, con el precio y "
              "la casa que estaban disponibles en ese momento. Todas se califican aquí "
              "mañana por la mañana.",
    },
    "count_line_none": {
        "en": "No plays on the card today. The board was scanned and nothing cleared the "
              "edge threshold — that's a normal result, not an outage.",
        "es": "Hoy no hay jugadas en la cartelera. Se escaneó la pizarra y nada superó el "
              "umbral de ventaja — ese es un resultado normal, no una falla.",
    },
    "record_intro": {
        "en": "{n} graded plays, {p} still in flight. Nothing removed, nothing re-priced "
              "after the fact. The losing stretches are on this page too — they're the point.",
        "es": "{n} jugadas calificadas, {p} todavía en curso. Nada eliminado, nada "
              "revaluado después del hecho. Las rachas perdedoras también están en esta "
              "página — de eso se trata.",
    },
    "record_intro_empty": {
        "en": "This log starts empty, on purpose. Every play the scanner posts lands here "
              "the next morning — graded against the final score, winners and losers "
              "alike, and never edited afterward. Check back once the first cards have run.",
        "es": "Este registro empieza vacío, a propósito. Cada jugada que publica el "
              "escáner aparece aquí a la mañana siguiente — calificada contra el marcador "
              "final, ganadoras y perdedoras por igual, y nunca editada después. Vuelve "
              "cuando hayan corrido las primeras carteleras.",
    },
    "months_line": {
        "en": "{n} losing months out of {total}. Any record without red months has been edited.",
        "es": "{n} meses perdedores de {total}. Cualquier historial sin meses en rojo ha "
              "sido editado.",
    },
    "months_line_empty": {
        "en": "The monthly chart fills in as soon as the first month of plays has been graded.",
        "es": "El gráfico mensual se llena en cuanto se califique el primer mes de jugadas.",
    },
    "log_heading":       {"en": "The last {n} graded plays",
                          "es": "Las últimas {n} jugadas calificadas"},
    "log_heading_empty": {"en": "Play log", "es": "Registro de jugadas"},
    "drawdown":       {"en": "Worst peak-to-trough run so far: {v}.",
                       "es": "Peor racha de pico a valle hasta ahora: {v}."},
    "drawdown_empty": {"en": "Average so far across plays with a late line: {v}.",
                       "es": "Promedio hasta ahora en jugadas con línea tardía: {v}."},
    "eyebrow_posted": {"en": "{date} · Posted {time}",
                       "es": "{date} · Publicada a las {time}"},
    "eyebrow_scan":   {"en": "Board scanned · Next card posts at {time}",
                       "es": "Pizarra escaneada · La próxima cartelera sale a las {time}"},
    "last_graded_card": {"en": "the last graded card",
                         "es": "la última cartelera calificada"},
}


def t(key: str, lang: str = "en", **kw) -> str:
    """Look up a string. A missing key is loud rather than silent — a blank
    where a sentence should be is far harder to notice than a marker."""
    entry = T.get(key)
    if entry is None:
        return f"[[{key}]]"
    text = entry.get(lang) or entry.get("en", f"[[{key}]]")
    return text.format(**kw) if kw else text


def plural(n: int, lang: str) -> str:
    """The 's' that both languages happen to share for regular plurals.

    Callers pass this for every countable string even when the English
    template has no {s} — Spanish inflects adjectives English leaves alone
    ("1 flagged" / "1 marcado", "2 flagged" / "2 marcados"), and str.format
    ignores a keyword the template doesn't use. Supplying it unconditionally
    is what stops that asymmetry becoming a KeyError in one language only.
    """
    return "" if n == 1 else "s"


def long_date(dt, lang: str = "en") -> str:
    """'Wednesday, August 26, 2026' / 'miércoles, 26 de agosto de 2026'."""
    wd = WEEKDAYS[lang][dt.weekday()]
    mo = MONTHS[lang][dt.month - 1]
    if lang == "es":
        return f"{wd}, {dt.day} de {mo} de {dt.year}"
    return f"{wd}, {mo} {dt.day}, {dt.year}"


MONTHS_SHORT = {
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
           "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "es": ["ene", "feb", "mar", "abr", "may", "jun",
           "jul", "ago", "sep", "oct", "nov", "dic"],
}


def short_date(dt, lang: str = "en") -> str:
    """'Aug 26' / '26 ago'. Spanish puts the day first, as it does everywhere."""
    mo = MONTHS_SHORT[lang][dt.month - 1]
    return f"{dt.day} {mo}" if lang == "es" else f"{mo} {dt.day}"


def day_and_date(dt, lang: str = "en") -> str:
    """'Wednesday, August 26' / 'miércoles, 26 de agosto' — no year."""
    wd = WEEKDAYS[lang][dt.weekday()]
    mo = MONTHS[lang][dt.month - 1]
    if lang == "es":
        return f"{wd}, {dt.day} de {mo}"
    return f"{wd}, {mo} {dt.day}"


def reason_text(reason, lang: str = "en") -> str:
    """Render one stored reason.

    Plays written before reasons became structured data are plain strings.
    Those are passed through untouched — the archive is never rewritten, so
    an old English reason stays English rather than vanishing.
    """
    if isinstance(reason, str):
        return reason
    if not isinstance(reason, dict):
        return ""
    key = reason.get("k", "")
    template = REASONS.get(lang, REASONS["en"]).get(key)
    if not template:
        return ""
    try:
        return template.format(**{k: v for k, v in reason.items() if k != "k"})
    except (KeyError, IndexError):
        return ""

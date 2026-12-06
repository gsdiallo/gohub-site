<?php
/**
 * GoHUB — inscription à la note trimestrielle (newsletter).
 *
 * À déposer à la racine du site, à côté de index.html, comme envoi.php.
 * Le formulaire envoie : email, consent, lang, site (pot de miel).
 * Réponse JSON : {"ok": true} ou {"ok": false, "error": "..."}.
 *
 * Les adresses sont stockées dans newsletter/abonnes.csv (une ligne par
 * inscription : date ; e-mail ; langue ; IP ; origine). Le dossier est
 * protégé par un .htaccess qui interdit l'accès direct.
 */

declare(strict_types=1);

const DOSSIER = __DIR__ . '/newsletter';
const FICHIER = DOSSIER . '/abonnes.csv';

header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');

function repondre(array $payload, int $code = 200): void
{
    http_response_code($code);
    echo json_encode($payload, JSON_UNESCAPED_UNICODE);
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    repondre(['ok' => false, 'error' => 'Méthode non autorisée.'], 405);
}

$champ = static function (string $nom): string {
    $valeur = $_POST[$nom] ?? '';
    if (!is_string($valeur)) {
        return '';
    }
    $valeur = str_replace(["\r", "\0"], '', $valeur);
    return trim(mb_substr($valeur, 0, 320));
};

// -------------------------------------------------------- pot de miel (bots)
if ($champ('site') !== '') {
    repondre(['ok' => true]); // on ne dit rien au robot
}

$email   = $champ('email');
$consent = $champ('consent');
$lang    = $champ('lang') === 'en' ? 'en' : 'fr';

if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    repondre(['ok' => false, 'error' => "Merci d'indiquer une adresse e-mail valide."], 422);
}
if ($consent === '') {
    repondre(['ok' => false, 'error' => 'Merci de cocher la case de consentement.'], 422);
}

// ------------------------------------------------------------ anti-flood simple
$ip  = $_SERVER['REMOTE_ADDR'] ?? '';
$cle = sys_get_temp_dir() . '/gohub_nl_' . md5($ip);
if (is_file($cle) && (time() - (int) filemtime($cle)) < 10) {
    repondre(['ok' => false, 'error' => 'Merci de patienter quelques secondes avant de renvoyer.'], 429);
}
@touch($cle);

if (!is_dir(DOSSIER) && !@mkdir(DOSSIER, 0770, true) && !is_dir(DOSSIER)) {
    repondre(['ok' => false, 'error' => "L'inscription n'a pas abouti. Réessayez plus tard."], 500);
}

// ------------------------------------------------------- déjà inscrit ? (idempotent)
$deja = false;
if (is_file(FICHIER)) {
    $lecture = @fopen(FICHIER, 'r');
    if ($lecture !== false) {
        while (($ligne = fgetcsv($lecture, 0, ';')) !== false) {
            if (isset($ligne[1]) && strcasecmp(trim((string) $ligne[1]), $email) === 0) {
                $deja = true;
                break;
            }
        }
        fclose($lecture);
    }
}

if (!$deja) {
    $neuf = !is_file(FICHIER);
    $flux = @fopen(FICHIER, 'a');
    if ($flux === false) {
        repondre(['ok' => false, 'error' => "L'inscription n'a pas abouti. Réessayez plus tard."], 500);
    }
    flock($flux, LOCK_EX);
    if ($neuf) {
        fputcsv($flux, ['date', 'email', 'langue', 'ip', 'origine'], ';', '"', '\\');
    }
    fputcsv($flux, [date('c'), $email, $lang, $ip, 'ressources'], ';', '"', '\\');
    flock($flux, LOCK_UN);
    fclose($flux);
    @chmod(FICHIER, 0660);

    // prévenir le cabinet (facultatif, silencieux en cas d'échec)
    @mail(
        'contact@gohub.com',
        '=?UTF-8?B?' . base64_encode('[Site GoHUB] Nouvelle inscription à la note') . '?=',
        "Nouvelle inscription à la note trimestrielle\n\n" . $email . "\n" . date('d/m/Y H:i') . "\n",
        "From: GoHUB <no-reply@gohub.com>\r\nContent-Type: text/plain; charset=UTF-8\r\nMIME-Version: 1.0",
        '-fno-reply@gohub.com'
    );
}

repondre(['ok' => true]);

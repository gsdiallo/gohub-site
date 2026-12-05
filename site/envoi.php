<?php
/**
 * GoHUB — réception du formulaire de contact.
 *
 * À déposer à la racine du site, à côté de index.html (hébergement PHP : OVH, cPanel…).
 * Fonctionne sans dépendance. Le formulaire envoie ces champs :
 *   name, org, email, phone, type, message, consent, lang, site (pot de miel)
 *
 * Le script répond en JSON : {"ok": true} ou {"ok": false, "error": "..."}.
 */

declare(strict_types=1);

// ---------------------------------------------------------------- réglages
const DESTINATAIRE   = 'contact@gohub.com';       // boîte à créer sur le domaine
const EXPEDITEUR     = 'no-reply@gohub.com';      // doit exister sur le domaine (anti-spam)
const COPIE_SILENCIEUSE = '';                     // ex. 'gsdiallo@gohub.com' pour un double envoi
const SUJET_PREFIXE  = '[Site GoHUB]';
const JOURNAL        = __DIR__ . '/envoi.log';    // journal local facultatif (à protéger)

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
    return trim(mb_substr($valeur, 0, 4000));
};

// -------------------------------------------------------- pot de miel (bots)
if ($champ('site') !== '') {
    repondre(['ok' => true]); // on ne dit rien au robot
}

$nom     = $champ('name');
$org     = $champ('org');
$email   = $champ('email');
$tel     = $champ('phone');
$type    = $champ('type');
$message = $champ('message');
$consent = $champ('consent');
$lang    = $champ('lang') === 'en' ? 'en' : 'fr';

$erreurs = [];
if ($nom === '')     { $erreurs[] = 'nom'; }
if ($org === '')     { $erreurs[] = 'organisation'; }
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) { $erreurs[] = 'e-mail'; }
if (mb_strlen($message) < 20) { $erreurs[] = 'message'; }
if ($consent === '') { $erreurs[] = 'consentement'; }

if ($erreurs) {
    repondre(['ok' => false, 'error' => 'Champs à compléter : ' . implode(', ', $erreurs) . '.'], 422);
}

// ------------------------------------------------------------ anti-flood simple
$ip = $_SERVER['REMOTE_ADDR'] ?? '';
$cleFlood = sys_get_temp_dir() . '/gohub_form_' . md5($ip);
if (is_file($cleFlood) && (time() - (int) filemtime($cleFlood)) < 20) {
    repondre(['ok' => false, 'error' => 'Merci de patienter quelques secondes avant de renvoyer.'], 429);
}
@touch($cleFlood);

// --------------------------------------------------------------- composition
$sujet = SUJET_PREFIXE . ' ' . ($lang === 'en' ? 'Contact request' : 'Demande de contact')
       . ($org !== '' ? ' — ' . $org : '');

$lignes = [
    $lang === 'en' ? 'New contact request from the website' : 'Nouvelle demande depuis le site',
    str_repeat('=', 46),
    'Nom        : ' . $nom,
    'Organisation : ' . $org,
    'E-mail     : ' . $email,
    'Téléphone  : ' . ($tel !== '' ? $tel : '—'),
    'Type       : ' . ($type !== '' ? $type : '—'),
    'Langue     : ' . $lang,
    'Adresse IP : ' . $ip,
    'Date       : ' . date('d/m/Y H:i'),
    str_repeat('-', 46),
    $message,
];

$corps = implode("\r\n", $lignes);

$entetes = [
    'From: GoHUB <' . EXPEDITEUR . '>',
    'Reply-To: ' . mb_encode_mimeheader($nom, 'UTF-8') . ' <' . $email . '>',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
    'MIME-Version: 1.0',
    'X-Mailer: gohub-site',
];
if (COPIE_SILENCIEUSE !== '') {
    $entetes[] = 'Bcc: ' . COPIE_SILENCIEUSE;
}

$envoye = @mail(
    DESTINATAIRE,
    '=?UTF-8?B?' . base64_encode($sujet) . '?=',
    $corps,
    implode("\r\n", $entetes),
    '-f' . EXPEDITEUR
);

if (!$envoye) {
    // trace locale pour diagnostiquer un hébergement qui bloque mail()
    @file_put_contents(
        JOURNAL,
        date('c') . ' ECHEC ' . $email . ' ' . $org . PHP_EOL,
        FILE_APPEND
    );
    repondre([
        'ok' => false,
        'error' => "L'envoi n'a pas abouti. Écrivez-nous directement à " . DESTINATAIRE . '.',
    ], 500);
}

repondre(['ok' => true]);

<?php
$fichier = "basedonnee.txt";
if (file_exists($fichier)) {
    $ID = file($fichier);
    $nbrID = count($ID);
} else {
    $nbrID = 0;
}
$nom = $_POST['username'] ?? '';
$email = $_POST['email'] ?? '';
$password = $_POST['password'] ?? '';
if (!empty($nom) && !empty($email) && !empty($password)) {
    $file = fopen($fichier, "a");
    $nbrID = $nbrID + 1;
    $texte = "ID : " . $nbrID .
             " | Nom : " . $nom .
             " | Email : " . $email .
             PHP_EOL;
    fwrite($file, $texte);
    fclose($file);
    echo "Inscription enregistrée avec succès !";
} else {
    echo "Veuillez remplir tous les champs.";
}

?>


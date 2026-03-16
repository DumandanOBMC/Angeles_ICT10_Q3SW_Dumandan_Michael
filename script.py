function checkbutton(){

registered = document.getElementById("registerrr").value;
medical = document.getElementById("medicalll").value;
grade = parseInt(document.getElementById("gradesss").value);
section = document.getElementById("sectionsss").value;

let message = "";

if (registered != "yes"){
    message = "You have to register first";
}

else if (medical != "yes"){
    message = "You need medical clearance first";
}

else if ((grade == 8 && section == "Emerald") || (grade == 9 && section == "Emerald") || (grade == 11 && section == "Amorsolo")){
    message = 'You are team Red Bulldogs';
}

else if ((grade == 8 && section == "Ruby") || (grade == 9 && section == "Ruby") || (grade == 11 && section == "Luna")){
    message = 'You are team Blue Bears';
}

else if ((grade == 7 && section == "Emerald") || (grade == 10 && section == "Emerald") || (grade == 12 && section == "Jose")){
    message = ' You are team Green Hornets';
}

else if ((grade == 7 && section == "Ruby") || (grade == 10 && section == "Ruby") || (grade == 12 && section == "Tinio")){
    message = 'You are team Yellow Tigers';
}

document.getElementById("result").innerHTML = message;

}
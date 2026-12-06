const menuButton = document.getElementById("menu-icon");
const navigation = document.getElementById("nav-links");

if (menuButton && navigation) {
  menuButton.addEventListener("click", () => {
    navigation.parentElement.classList.toggle("open");
  });

  navigation.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      navigation.parentElement.classList.remove("open");
    });
  });
}

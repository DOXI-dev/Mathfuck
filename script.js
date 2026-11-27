const show = document.getElementById("show");

let stack = [];

function get(button) {
  if (button === "EML" || button === "1"){
    show.textContent = button;
  }

  if (button === "ENTER" && ["1", "EML"].includes(show.textContent)){
    stack.unshift(show.textContent);
    show.textContent = "";
  }

  if (stack.length >= 3 && stack[0] === "EML"){
    stack.shift();

    let b = parseFloat(stack.shift());
    let a = parseFloat(stack.shift());

    let res = Math.exp(a) - Math.log(b);

    if (isFinite(res)) {
      stack.unshift(res);
      show.textContent = String(Number(res.toFixed(6)));
    } else {
      show.textContent = "ERROR";
    }
  }
}
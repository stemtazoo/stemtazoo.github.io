document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-dram-demo]").forEach(demo => {
    const get = key => demo.querySelector("[data-dram-" + key + "]");
    let charge = 100;
    let powered = true;
    let lost = false;

    function render(message) {
      get("charge").textContent = String(charge);
      get("power").textContent = powered ? "電源：ON" : "電源：OFF";
      get("plates").setAttribute("fill", lost ? "#b45309" : "#0f766e");
      demo.querySelectorAll("[data-dram-pair]").forEach(pair => {
        pair.style.visibility = Number(pair.dataset.dramPair) < charge / 20 ? "visible" : "hidden";
      });
      get("bar").style.width = charge + "%";
      get("bar").style.backgroundColor = lost ? "#b45309" : "#0f766e";
      get("bit").textContent = !powered ? "電源OFF：保持不可" :
        lost ? "元の1を保証できない" : "記憶：1";
      get("status").textContent = message;
      get("step").disabled = !powered || charge === 0;
      get("refresh").disabled = !powered || lost;
      get("off").disabled = !powered;
    }

    get("step").addEventListener("click", () => {
      if (!powered || charge === 0) return;
      charge = Math.max(0, charge - 20);
      lost = lost || charge < 40;
      render(lost ? "電荷が下限を下回りました。元の1を保証できません。" :
        "電荷が減りました。まだ1を判別できるのでリフレッシュできます。");
    });
    get("refresh").addEventListener("click", () => {
      if (!powered || lost) return;
      charge = 100;
      render("1を判別して書き戻し、電荷量が100に戻りました。");
    });
    get("off").addEventListener("click", () => {
      powered = false;
      lost = true;
      charge = 0;
      render("電源を切ると情報を保持できません（教材では電荷量を0と表示）。");
    });
    get("reset").addEventListener("click", () => {
      powered = true;
      lost = false;
      charge = 100;
      render("電源を入れ、改めて1を書き込みました。");
    });
    get("controls").hidden = false;
    render("1を書き込んだ直後です。「時間を進める」を押してみましょう。");
  });
});

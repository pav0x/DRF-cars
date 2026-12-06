const root = document.querySelector("#app");
const endpoint = "/api/cars/";
const fieldLabels = {
    brand: "Марка",
    author: "Автор",
    model_name: "Модель",
    horsepower: "Мощность",
};

if (typeof Vue === "undefined") {
    const notice = document.createElement("p");
    notice.className = "error";
    notice.setAttribute("role", "alert");
    notice.textContent = "Не удалось загрузить Vue. Проверьте подключение и обновите страницу.";
    root.append(notice);
} else {
    Vue.createApp({
        data() {
            return {
                cars: [],
                loading: true,
                saving: false,
                error: "",
                form: { brand: "", model_name: "", horsepower: "" },
            };
        },
        async mounted() {
            if (root.dataset.page !== "catalog") return;
            try {
                const response = await fetch(endpoint, { headers: { Accept: "application/json" } });
                if (!response.ok) throw new Error();
                const data = await response.json();
                this.cars = Array.isArray(data) ? data : data.results;
                if (!Array.isArray(this.cars)) throw new Error();
            } catch {
                this.error = "Не удалось загрузить каталог. Обновите страницу.";
            } finally {
                this.loading = false;
            }
        },
        methods: {
            async save(event) {
                if (this.saving) return;
                this.error = "";
                this.saving = true;
                try {
                    const csrf = event.currentTarget.elements.csrfmiddlewaretoken.value;
                    const response = await fetch(endpoint, {
                        method: "POST",
                        headers: {
                            Accept: "application/json",
                            "Content-Type": "application/json",
                            "X-CSRFToken": csrf,
                        },
                        body: JSON.stringify({ ...this.form, author: event.currentTarget.dataset.author }),
                    });
                    if (response.status === 400) {
                        const errors = await response.json();
                        this.error = Object.entries(errors).map(([field, messages]) => {
                            const prefix = fieldLabels[field] ? fieldLabels[field] + ": " : "";
                            return prefix + [messages].flat().join(" ");
                        }).join(" ");
                    } else if (response.status === 401 || response.status === 403) {
                        this.error = "Не удалось подтвердить вход. Обновите страницу и войдите снова.";
                    } else if (!response.ok) {
                        throw new Error();
                    } else {
                        window.location.assign("/");
                    }
                } catch {
                    this.error = "Не удалось сохранить автомобиль. Проверьте подключение.";
                } finally {
                    this.saving = false;
                }
            },
        },
    }).mount(root);
}


// StockWise - UI Interactions (Theme Toggle, Responsive Sidebar, Flash Dismiss)

document.addEventListener("DOMContentLoaded", function () {
    var html = document.documentElement;
    var themeToggle = document.getElementById("themeToggle");
    var themeLabel = document.getElementById("themeLabel");
    var sidebar = document.getElementById("sidebar");
    var sidebarBackdrop = document.getElementById("sidebarBackdrop");
    var menuToggle = document.getElementById("menuToggle");
    var sidebarClose = document.getElementById("sidebarClose");

    function updateThemeButton(theme) {
        if (!themeToggle) {
            return;
        }
        var isDark = theme === "dark";
        themeToggle.setAttribute(
            "aria-label",
            isDark ? "Switch to light mode" : "Switch to dark mode"
        );
        if (themeLabel) {
            themeLabel.textContent = isDark ? "Light" : "Dark";
        }
    }

    function applyTheme(theme) {
        var normalized = theme === "dark" ? "dark" : "light";
        html.setAttribute("data-theme", normalized);
        updateThemeButton(normalized);
        try {
            localStorage.setItem("stockwise-theme", normalized);
        } catch (e) {
            // Ignore storage errors (e.g., restricted browsing mode)
        }
    }

    updateThemeButton(html.getAttribute("data-theme") || "light");

    if (themeToggle) {
        themeToggle.addEventListener("click", function () {
            var current = html.getAttribute("data-theme") === "dark" ? "dark" : "light";
            applyTheme(current === "dark" ? "light" : "dark");
        });
    }

    function openSidebar() {
        if (!sidebar || !sidebarBackdrop) {
            return;
        }
        sidebar.classList.add("open");
        sidebarBackdrop.classList.add("open");
        if (menuToggle) {
            menuToggle.setAttribute("aria-expanded", "true");
        }
    }

    function closeSidebar() {
        if (!sidebar || !sidebarBackdrop) {
            return;
        }
        sidebar.classList.remove("open");
        sidebarBackdrop.classList.remove("open");
        if (menuToggle) {
            menuToggle.setAttribute("aria-expanded", "false");
        }
    }

    if (menuToggle) {
        menuToggle.addEventListener("click", function () {
            if (sidebar && sidebar.classList.contains("open")) {
                closeSidebar();
            } else {
                openSidebar();
            }
        });
    }

    if (sidebarClose) {
        sidebarClose.addEventListener("click", closeSidebar);
    }

    if (sidebarBackdrop) {
        sidebarBackdrop.addEventListener("click", closeSidebar);
    }

    document.addEventListener("keydown", function (event) {
        if (event.key === "Escape") {
            closeSidebar();
            closeProductModal();
            closeUndoModal();
        }
    });

    var dismissButtons = document.querySelectorAll(".flash-dismiss");
    dismissButtons.forEach(function (btn) {
        btn.addEventListener("click", function () {
            var item = btn.closest(".flash-item");
            if (item) {
                item.remove();
            }
        });
    });

    // Auto-submit inventory status filter when changed
    var statusFilter = document.getElementById("statusFilter");
    var filterForm = document.getElementById("inventoryFilterForm");
    if (statusFilter && filterForm) {
        statusFilter.addEventListener("change", function () {
            filterForm.submit();
        });
    }

    // Product details modal
    var productModal = document.getElementById("productModal");
    var modalClose = document.getElementById("modalClose");
    var modalDone = document.getElementById("modalDone");
    var modalTitle = document.getElementById("modalTitle");
    var modalId = document.getElementById("modalId");
    var modalStatus = document.getElementById("modalStatus");
    var modalQty = document.getElementById("modalQty");
    var modalPrice = document.getElementById("modalPrice");
    var modalValue = document.getElementById("modalValue");
    var modalAlert = document.getElementById("modalAlert");
    var modalUpdateLink = document.getElementById("modalUpdateLink");

    function closeProductModal() {
        if (!productModal) {
            return;
        }
        productModal.hidden = true;
        productModal.setAttribute("aria-hidden", "true");
    }

    function openProductModal(button) {
        if (!productModal) {
            return;
        }

        var status = button.getAttribute("data-status") || "";
        var alertText = button.getAttribute("data-alert") || "";
        var pillClass = "pill-success";
        if (status === "LOW STOCK") {
            pillClass = "pill-warning";
        } else if (status === "OUT OF STOCK") {
            pillClass = "pill-danger";
        }

        modalTitle.textContent = button.getAttribute("data-name") || "Product";
        modalId.textContent = button.getAttribute("data-id") || "-";
        modalQty.textContent = button.getAttribute("data-qty") || "0";
        modalPrice.textContent = "\u20b9" + (button.getAttribute("data-price") || "0.00");
        modalValue.textContent = "\u20b9" + (button.getAttribute("data-value") || "0.00");

        var badge = document.createElement("span");
        badge.className = "pill " + pillClass;
        badge.textContent = status;
        modalStatus.innerHTML = "";
        modalStatus.appendChild(badge);

        if (alertText !== "") {
            modalAlert.textContent = alertText;
            modalAlert.className = "modal-alert " + (status === "OUT OF STOCK" ? "alert-danger" : "alert-warning");
            modalAlert.hidden = false;
        } else {
            modalAlert.textContent = "";
            modalAlert.hidden = true;
        }

        if (modalUpdateLink) {
            modalUpdateLink.setAttribute("href", button.getAttribute("data-update-url") || "/update-stock");
        }

        productModal.hidden = false;
        productModal.setAttribute("aria-hidden", "false");
    }

    var viewButtons = document.querySelectorAll(".js-view-product");
    viewButtons.forEach(function (btn) {
        btn.addEventListener("click", function () {
            openProductModal(btn);
        });
    });

    if (modalClose) {
        modalClose.addEventListener("click", closeProductModal);
    }
    if (modalDone) {
        modalDone.addEventListener("click", closeProductModal);
    }
    if (productModal) {
        productModal.addEventListener("click", function (event) {
            if (event.target === productModal) {
                closeProductModal();
            }
        });
    }

    // Live selected product preview & projected stock hint on Update Stock page
    var stockSelect = document.getElementById("stockProductSelect");
    var stockQtyInput = document.getElementById("stockQuantityInput");
    var stockPreviewHint = document.getElementById("stockPreviewHint");
    var previewId = document.getElementById("previewId");
    var previewName = document.getElementById("previewName");
    var previewQty = document.getElementById("previewQty");
    var previewPrice = document.getElementById("previewPrice");
    var previewStatus = document.getElementById("previewStatus");

    function updateStockPreview() {
        if (!stockSelect || !previewId) {
            return;
        }
        var option = stockSelect.options[stockSelect.selectedIndex];
        if (!option || !option.value) {
            previewId.textContent = "\u2014";
            previewName.textContent = "Select a product";
            previewQty.textContent = "\u2014";
            previewPrice.textContent = "\u2014";
            previewStatus.textContent = "\u2014";
            if (stockPreviewHint) {
                stockPreviewHint.className = "form-hint";
                stockPreviewHint.textContent = "Must be a positive whole number. Stock can never go below 0.";
            }
            return;
        }

        var currentQty = parseInt(option.getAttribute("data-qty") || "0", 10);
        var status = option.getAttribute("data-status") || "";
        var pillClass = "pill-success";
        if (status === "LOW STOCK") {
            pillClass = "pill-warning";
        } else if (status === "OUT OF STOCK") {
            pillClass = "pill-danger";
        }

        previewId.textContent = option.value;
        previewName.textContent = option.getAttribute("data-name") || "";
        previewQty.textContent = String(currentQty);
        previewPrice.textContent = "\u20b9" + (option.getAttribute("data-price") || "0.00");

        var badge = document.createElement("span");
        badge.className = "pill " + pillClass;
        badge.textContent = status;
        previewStatus.innerHTML = "";
        previewStatus.appendChild(badge);

        if (stockPreviewHint && stockQtyInput) {
            var rawVal = stockQtyInput.value.trim();
            var opRadio = document.querySelector('input[name="operation"]:checked');
            var op = opRadio ? opRadio.value : "ADD";
            if (rawVal === "") {
                stockPreviewHint.className = "form-hint";
                stockPreviewHint.textContent = "Must be a positive whole number. Stock can never go below 0.";
                return;
            }
            var qty = Number(rawVal);
            if (!Number.isInteger(qty) || qty <= 0) {
                stockPreviewHint.className = "form-hint hint-error";
                stockPreviewHint.textContent = "Enter a positive whole number (1 or greater).";
                return;
            }
            var projected = op === "ADD" ? currentQty + qty : currentQty - qty;
            if (projected < 0) {
                stockPreviewHint.className = "form-hint hint-error";
                stockPreviewHint.textContent = "Insufficient stock: cannot remove " + qty + " when only " + currentQty + " available.";
            } else {
                stockPreviewHint.className = "form-hint hint-ok";
                stockPreviewHint.textContent = "Projected stock after update: " + projected + " unit(s).";
            }
        }
    }

    if (stockSelect) {
        updateStockPreview();
        stockSelect.addEventListener("change", updateStockPreview);
    }
    if (stockQtyInput) {
        stockQtyInput.addEventListener("input", updateStockPreview);
    }
    var opRadios = document.querySelectorAll('input[name="operation"]');
    opRadios.forEach(function (radio) {
        radio.addEventListener("change", updateStockPreview);
    });

    // Undo confirmation modal (prevents accidental double submission)
    var undoModal = document.getElementById("undoModal");
    var undoModalClose = document.getElementById("undoModalClose");
    var undoModalCancel = document.getElementById("undoModalCancel");
    var undoConfirmForm = document.getElementById("undoConfirmForm");
    var undoConfirmSubmit = document.getElementById("undoConfirmSubmit");

    function closeUndoModal() {
        if (!undoModal) {
            return;
        }
        undoModal.hidden = true;
        undoModal.setAttribute("aria-hidden", "true");
    }

    function openUndoModal() {
        if (!undoModal) {
            return;
        }
        undoModal.hidden = false;
        undoModal.setAttribute("aria-hidden", "false");
    }

    var undoTriggers = document.querySelectorAll(".js-open-undo");
    undoTriggers.forEach(function (btn) {
        btn.addEventListener("click", openUndoModal);
    });

    if (undoModalClose) {
        undoModalClose.addEventListener("click", closeUndoModal);
    }
    if (undoModalCancel) {
        undoModalCancel.addEventListener("click", closeUndoModal);
    }
    if (undoModal) {
        undoModal.addEventListener("click", function (event) {
            if (event.target === undoModal) {
                closeUndoModal();
            }
        });
    }
    if (undoConfirmForm && undoConfirmSubmit) {
        undoConfirmForm.addEventListener("submit", function () {
            undoConfirmSubmit.disabled = true;
            undoConfirmSubmit.textContent = "Undoing...";
        });
    }
});

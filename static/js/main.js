document.addEventListener('DOMContentLoaded', () => {
    const dropdownToggles = document.querySelectorAll('.dropdown-toggle');

    // Har dropdown button par click event lagao
    dropdownToggles.forEach(toggle => {
        toggle.addEventListener('click', (e) => {
            e.stopPropagation(); // Click event ko document tak jane se roko
            
            // Current toggle ke niche wale menu ko dhundo
            const currentMenu = toggle.nextElementSibling;

            // Baaki saare menus ko band karo (taaki ek waqt me ek hi khule)
            document.querySelectorAll('.dropdown-menu').forEach(menu => {
                if (menu !== currentMenu) {
                    menu.classList.remove('show-dropdown');
                }
            });

            // Is wale menu ko toggle karo (khula hai to band, band hai to khula)
            currentMenu.classList.toggle('show-dropdown');
        });
    });

    // Screen par kahin bhi bahar click karne par dropdown band ho jaye
    document.addEventListener('click', () => {
        document.querySelectorAll('.dropdown-menu').forEach(menu => {
            menu.classList.remove('show-dropdown');
        });
    });

    // Mobile Hamburger Menu (Optional)
    const hamburger = document.querySelector('.hamburger');
    const navLinks = document.querySelector('.nav-links');
    if (hamburger) {
        hamburger.addEventListener('click', () => {
            navLinks.classList.toggle('active');
        });
    }
});

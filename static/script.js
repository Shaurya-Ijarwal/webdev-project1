document.addEventListener('DOMContentLoaded', () => {

    // --- Mobile Menu Toggle ---
    const mobileMenuBtn = document.getElementById('mobileMenuBtn');
    const mobileMenu = document.getElementById('mobileMenu');
    
    if (mobileMenuBtn && mobileMenu) {
        mobileMenuBtn.addEventListener('click', () => {
            const isOpen = mobileMenu.style.display === 'flex';
            mobileMenu.style.display = isOpen ? 'none' : 'flex';
            mobileMenuBtn.innerHTML = isOpen ? '<i class="fa-solid fa-bars"></i>' : '<i class="fa-solid fa-xmark"></i>';
        });
    }

    // --- Booking Page: Display Mentor Availability ---
    const mentorSelect = document.getElementById('mentor_id');
    const availBanner = document.getElementById('availBanner');
    const availText = document.getElementById('availText');

    function updateAvailability() {
        if (!mentorSelect) return;
        const selectedOption = mentorSelect.options[mentorSelect.selectedIndex];
        const availability = selectedOption.getAttribute('data-avail');
        
        if (availability) {
            availText.textContent = availability;
            availBanner.style.display = 'flex';
        } else {
            availBanner.style.display = 'none';
        }
    }

    if (mentorSelect) {
        mentorSelect.addEventListener('change', updateAvailability);
        // Run once on load in case a mentor was pre-selected via query params
        updateAvailability();
    }

    // --- Forum: Comments Section Toggle ---
    const toggleButtons = document.querySelectorAll('.toggle-comments-btn');
    toggleButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const postId = btn.getAttribute('data-post-id');
            const commentSection = document.getElementById(`comments-${postId}`);
            if (commentSection) {
                const isHidden = commentSection.style.display === 'none';
                commentSection.style.display = isHidden ? 'block' : 'none';
                btn.classList.toggle('active', isHidden);
            }
        });
    });

    // --- Dashboard: Tab Switching ---
    const tabButtons = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');

    tabButtons.forEach(button => {
        button.addEventListener('click', () => {
            const tabName = button.getAttribute('data-tab');
            
            // Remove active classes
            tabButtons.forEach(btn => btn.classList.remove('active'));
            tabContents.forEach(content => content.classList.remove('active'));
            
            // Add active classes
            button.classList.add('active');
            const targetContent = document.getElementById(`tab-${tabName}`);
            if (targetContent) {
                targetContent.classList.add('active');
            }
        });
    });

    // --- Dashboard API Action: Approve/Reject Booking ---
    const bookingsTable = document.querySelector('.dashboard-table');
    if (bookingsTable) {
        bookingsTable.addEventListener('click', async (e) => {
            const targetBtn = e.target.closest('.approve-btn, .reject-btn');
            if (!targetBtn) return;

            const bookingId = targetBtn.getAttribute('data-id');
            const isApprove = targetBtn.classList.contains('approve-btn');
            const status = isApprove ? 'Approved' : 'Rejected';

            try {
                const response = await fetch(`/api/booking/${bookingId}/status`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ status: status })
                });

                const result = await response.json();
                if (result.success) {
                    // Update Status Badge in UI
                    const badge = document.getElementById(`badge-${bookingId}`);
                    if (badge) {
                        badge.textContent = status;
                        badge.className = `status-badge badge-${status.toLowerCase()}`;
                    }

                    // Replace Action Buttons with text
                    const actionsDiv = document.getElementById(`actions-${bookingId}`);
                    if (actionsDiv) {
                        actionsDiv.innerHTML = '<span class="text-muted text-xs">Processed</span>';
                    }

                    // Dynamically recalculate/update Dashboard Stats
                    updateDashboardStats();
                } else {
                    alert('Error updating status: ' + result.error);
                }
            } catch (err) {
                console.error(err);
                alert('An error occurred. Please try again.');
            }
        });
    }

    // Helper to dynamically calculate stats based on the table rows
    function updateDashboardStats() {
        const rows = document.querySelectorAll('.dashboard-table tbody tr');
        if (rows.length === 0) return;

        let total = rows.length;
        let approved = 0;
        let pending = 0;

        rows.forEach(row => {
            const badge = row.querySelector('.status-badge');
            if (badge) {
                const txt = badge.textContent.trim();
                if (txt === 'Approved') approved++;
                else if (txt === 'Pending') pending++;
            }
        });

        const rate = total > 0 ? ((approved / total) * 100).toFixed(1) : 0;

        // Update elements if they exist
        const totalEl = document.getElementById('stat-total');
        const approvedEl = document.getElementById('stat-approved');
        const pendingEl = document.getElementById('stat-pending');
        const rateEl = document.getElementById('stat-rate');

        if (totalEl) totalEl.textContent = total;
        if (approvedEl) approvedEl.textContent = approved;
        if (pendingEl) pendingEl.textContent = pending;
        if (rateEl) rateEl.textContent = `${rate}%`;
    }

    // --- Dashboard API Action: Delete Mentor Profile ---
    const mentorList = document.querySelector('.dashboard-mentors-list');
    if (mentorList) {
        mentorList.addEventListener('click', async (e) => {
            const deleteBtn = e.target.closest('.delete-mentor-btn');
            if (!deleteBtn) return;

            const mentorId = deleteBtn.getAttribute('data-id');
            
            if (confirm('Are you sure you want to delete this mentor profile? All associated bookings will be deleted.')) {
                try {
                    const response = await fetch(`/api/mentor/${mentorId}/delete`, {
                        method: 'POST'
                    });
                    const result = await response.json();
                    
                    if (result.success) {
                        // Remove from DOM
                        const mentorItem = document.getElementById(`mentor-item-${mentorId}`);
                        if (mentorItem) {
                            mentorItem.remove();
                        }
                        // Refresh page or update stats if bookings were affected
                        window.location.reload();
                    } else {
                        alert('Error deleting mentor profile.');
                    }
                } catch (err) {
                    console.error(err);
                    alert('An error occurred.');
                }
            }
        });
    }

    // --- Dashboard API Action: Delete Forum Post ---
    const forumModerationList = document.querySelector('.dashboard-forum-list');
    if (forumModerationList) {
        forumModerationList.addEventListener('click', async (e) => {
            const deleteBtn = e.target.closest('.delete-post-btn');
            if (!deleteBtn) return;

            const postId = deleteBtn.getAttribute('data-id');

            if (confirm('Are you sure you want to delete this discussion post? All replies will be deleted.')) {
                try {
                    const response = await fetch(`/api/forum-post/${postId}/delete`, {
                        method: 'POST'
                    });
                    const result = await response.json();
                    
                    if (result.success) {
                        const forumItem = document.getElementById(`forum-item-${postId}`);
                        if (forumItem) {
                            forumItem.remove();
                        }
                    } else {
                        alert('Error deleting forum post.');
                    }
                } catch (err) {
                    console.error(err);
                    alert('An error occurred.');
                }
            }
        });
    }
});

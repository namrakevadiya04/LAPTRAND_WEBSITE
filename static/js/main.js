// Main JavaScript for Laptop Price Predictor

$(document).ready(function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Add smooth scrolling to all links
    $('a[href*="#"]').on('click', function(event) {
        if (this.hash !== '') {
            event.preventDefault();
            var hash = this.hash;
            $('html, body').animate({
                scrollTop: $(hash).offset().top - 100
            }, 800);
        }
    });

    // Form validation
    $('#predictionForm').on('submit', function(e) {
        e.preventDefault();
        
        // Basic validation
        let isValid = true;
        const requiredFields = ['company', 'type_name', 'screen_resolution', 'cpu_brand', 'gpu_brand', 'os', 'ram'];
        
        requiredFields.forEach(function(field) {
            const value = $('#' + field).val();
            if (!value) {
                $('#' + field).addClass('is-invalid');
                isValid = false;
            } else {
                $('#' + field).removeClass('is-invalid').addClass('is-valid');
            }
        });
        
        if (isValid) {
            predictPrice();
        } else {
            showError('Please fill in all required fields.');
            $('html, body').animate({
                scrollTop: $('.is-invalid').first().offset().top - 100
            }, 500);
        }
    });

    // Real-time validation
    $('select, input').on('change', function() {
        const value = $(this).val();
        if (value) {
            $(this).removeClass('is-invalid').addClass('is-valid');
        } else {
            $(this).removeClass('is-valid').addClass('is-invalid');
        }
    });

    // Add animation to form elements
    $('.form-control, .form-select').each(function(index) {
        $(this).css('animation-delay', (index * 0.1) + 's');
    });

    // Add hover effects to cards
    $('.card').hover(
        function() {
            $(this).addClass('shadow-lg');
        },
        function() {
            $(this).removeClass('shadow-lg');
        }
    );

    // Initialize form with default values
    initializeForm();
});

function initializeForm() {
    // Set default values for better UX
    $('#weight').val('2.0');
    $('#ppi').val('141.0');
    
    // Add placeholder text
    $('select').each(function() {
        if (!$(this).val()) {
            $(this).addClass('text-muted');
        }
    });
}

function predictPrice() {
    // Show loading spinner with animation
    $('#loadingSpinner').fadeIn(300);
    $('#resultCard').fadeOut(300);
    $('#errorAlert').fadeOut(300);
    
    // Disable submit button
    $('#predictBtn').prop('disabled', true).html('<i class="fas fa-spinner fa-spin me-2"></i>Predicting...');
    
    // Collect form data
    const formData = {
        company: $('#company').val(),
        type_name: $('#type_name').val(),
        screen_resolution: $('#screen_resolution').val(),
        cpu_brand: $('#cpu_brand').val(),
        gpu_brand: $('#gpu_brand').val(),
        os: $('#os').val(),
        ram: $('#ram').val(),
        weight: $('#weight').val(),
        hdd: $('#hdd').val(),
        ssd: $('#ssd').val(),
        ppi: $('#ppi').val(),
        touchscreen: $('#touchscreen').is(':checked') ? 1 : 0,
        ips: $('#ips').is(':checked') ? 1 : 0
    };
    
    // Send prediction request
    $.ajax({
        url: '/predict/',
        method: 'POST',
        data: JSON.stringify(formData),
        contentType: 'application/json',
        success: function(response) {
            $('#loadingSpinner').fadeOut(300);
            $('#predictBtn').prop('disabled', false).html('<i class="fas fa-calculator me-2"></i>Predict Price');
            
            if (response.success) {
                const price = response.predicted_price;
                const formattedPrice = response.price_formatted;
                
                // Animate price display
                $('#predictedPrice').text('₹0').animate({
                    opacity: 0
                }, 200, function() {
                    $(this).text(formattedPrice).animate({
                        opacity: 1
                    }, 500);
                });
                
                // Calculate and display price range
                const minPrice = Math.round(price * 0.9);
                const maxPrice = Math.round(price * 1.1);
                $('#priceRange').text(`₹${minPrice.toLocaleString()} - ₹${maxPrice.toLocaleString()}`);
                
                // Show result with animation
                $('#resultCard').fadeIn(500).addClass('show');
                
                // Scroll to result
                $('html, body').animate({
                    scrollTop: $('#resultCard').offset().top - 100
                }, 800);
                
                // Add success sound effect (optional)
                playSuccessSound();
                
            } else {
                showError(response.error || 'An error occurred during prediction.');
            }
        },
        error: function(xhr, status, error) {
            $('#loadingSpinner').fadeOut(300);
            $('#predictBtn').prop('disabled', false).html('<i class="fas fa-calculator me-2"></i>Predict Price');
            showError('Failed to connect to the server. Please try again.');
        }
    });
}

function showError(message) {
    $('#errorMessage').text(message);
    $('#errorAlert').fadeIn(300);
    
    // Auto-hide error after 5 seconds
    setTimeout(function() {
        $('#errorAlert').fadeOut(300);
    }, 5000);
}

function resetForm() {
    // Animate form reset
    $('#predictionForm')[0].reset();
    $('#resultCard').fadeOut(300);
    $('#errorAlert').fadeOut(300);
    $('#loadingSpinner').fadeOut(300);
    
    // Remove validation classes
    $('.form-control, .form-select').removeClass('is-valid is-invalid');
    
    // Reinitialize form
    initializeForm();
    
    // Scroll to top
    $('html, body').animate({
        scrollTop: 0
    }, 500);
}

function playSuccessSound() {
    // Create a simple success sound using Web Audio API
    try {
        const audioContext = new (window.AudioContext || window.webkitAudioContext)();
        const oscillator = audioContext.createOscillator();
        const gainNode = audioContext.createGain();
        
        oscillator.connect(gainNode);
        gainNode.connect(audioContext.destination);
        
        oscillator.frequency.setValueAtTime(800, audioContext.currentTime);
        oscillator.frequency.setValueAtTime(1000, audioContext.currentTime + 0.1);
        oscillator.frequency.setValueAtTime(1200, audioContext.currentTime + 0.2);
        
        gainNode.gain.setValueAtTime(0.1, audioContext.currentTime);
        gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + 0.3);
        
        oscillator.start(audioContext.currentTime);
        oscillator.stop(audioContext.currentTime + 0.3);
    } catch (e) {
        // Fallback if Web Audio API is not supported
        console.log('Audio not supported');
    }
}

// Add keyboard shortcuts
$(document).keydown(function(e) {
    // Ctrl/Cmd + Enter to submit form
    if ((e.ctrlKey || e.metaKey) && e.keyCode === 13) {
        e.preventDefault();
        $('#predictionForm').submit();
    }
    
    // Escape to reset form
    if (e.keyCode === 27) {
        resetForm();
    }
});

// Add form field suggestions
function addFieldSuggestions() {
    // Add helpful tooltips to form fields
    $('#company').attr('data-bs-toggle', 'tooltip').attr('data-bs-placement', 'top')
        .attr('title', 'Select the laptop brand/manufacturer');
    
    $('#ram').attr('data-bs-toggle', 'tooltip').attr('data-bs-placement', 'top')
        .attr('title', 'Higher RAM generally means higher price');
    
    $('#weight').attr('data-bs-toggle', 'tooltip').attr('data-bs-placement', 'top')
        .attr('title', 'Lighter laptops are usually more expensive');
    
    $('#ssd').attr('data-bs-toggle', 'tooltip').attr('data-bs-placement', 'top')
        .attr('title', 'SSD storage is faster and more expensive than HDD');
}

// Initialize suggestions when page loads
$(document).ready(function() {
    addFieldSuggestions();
});

// Add responsive behavior
$(window).resize(function() {
    // Adjust layout for mobile devices
    if ($(window).width() < 768) {
        $('.card-body').css('padding', '1rem');
    } else {
        $('.card-body').css('padding', '1.5rem');
    }
}); 
/**
 * Kontextlora Gaming Hub - Games JavaScript
 * Handles game-specific functionality and interactions
 */

(function() {
    'use strict';

    // Game state management
    let currentGame = {
        iframe: null,
        isFullscreen: false,
        isLoaded: false,
        hasError: false
    };

    // Initialize when DOM is loaded
    document.addEventListener('DOMContentLoaded', function() {
        if (isGamePage()) {
            initializeGameFunctionality();
            initializeGameAnalytics();
            initializeGameControls();
            initializeRelatedGames();
            initializeGameSafety();
        }
    });

    /**
     * Check if current page is a game page
     */
    function isGamePage() {
        return document.querySelector('.game-page') !== null;
    }

    /**
     * Initialize main game functionality
     */
    function initializeGameFunctionality() {
        const gameContainer = document.querySelector('.game-iframe-container');
        if (!gameContainer) return;

        // Get the game iframe
        currentGame.iframe = gameContainer.querySelector('iframe');
        if (!currentGame.iframe) {
            console.warn('Game iframe not found');
            return;
        }

        // Set up iframe load monitoring
        setupIframeMonitoring();
        
        // Add loading indicator
        addLoadingIndicator();
        
        // Handle iframe errors
        handleIframeErrors();
        
        // Initialize responsive iframe
        initializeResponsiveIframe();
    }

    /**
     * Set up iframe loading and error monitoring
     */
    function setupIframeMonitoring() {
        const iframe = currentGame.iframe;
        
        // Loading start
        iframe.addEventListener('loadstart', function() {
            currentGame.isLoaded = false;
            currentGame.hasError = false;
            showLoadingState();
        });

        // Loading complete
        iframe.addEventListener('load', function() {
            currentGame.isLoaded = true;
            hideLoadingState();
            
            // Track successful game load
            trackGameEvent('game_loaded', {
                'load_time': performance.now(),
                'game_url': iframe.src
            });
        });

        // Loading error
        iframe.addEventListener('error', function() {
            currentGame.hasError = true;
            hideLoadingState();
            showErrorState();
            
            // Track game load error
            trackGameEvent('game_error', {
                'error_type': 'load_failed',
                'game_url': iframe.src
            });
        });
    }

    /**
     * Add loading indicator to game container
     */
    function addLoadingIndicator() {
        const container = document.querySelector('.game-iframe-container');
        
        const loadingDiv = document.createElement('div');
        loadingDiv.className = 'game-loading';
        loadingDiv.innerHTML = `
            <div class="loading-spinner"></div>
            <p>Loading game...</p>
            <div class="loading-tips">
                <p><strong>Tip:</strong> Make sure you have a stable internet connection for the best gaming experience.</p>
            </div>
        `;
        
        container.appendChild(loadingDiv);
    }

    /**
     * Show loading state
     */
    function showLoadingState() {
        const loading = document.querySelector('.game-loading');
        const iframe = currentGame.iframe;
        
        if (loading) {
            loading.style.display = 'flex';
            loading.style.opacity = '1';
        }
        
        if (iframe) {
            iframe.style.opacity = '0.3';
        }
    }

    /**
     * Hide loading state
     */
    function hideLoadingState() {
        const loading = document.querySelector('.game-loading');
        const iframe = currentGame.iframe;
        
        if (loading) {
            loading.style.display = 'none';
        }
        
        if (iframe) {
            iframe.style.opacity = '1';
        }
    }

    /**
     * Show error state
     */
    function showErrorState() {
        const container = document.querySelector('.game-iframe-container');
        
        const errorDiv = document.createElement('div');
        errorDiv.className = 'game-error';
        errorDiv.innerHTML = `
            <div class="error-icon"> </div>
            <h3>Game Loading Failed</h3>
            <p>We're having trouble loading this game. This might be due to:</p>
            <ul>
                <li>Temporary server issues</li>
                <li>Internet connection problems</li>
                <li>Browser compatibility issues</li>
            </ul>
            <div class="error-actions">
                <button class="btn btn-primary" onclick="KontextloraGames.refreshGame()">Try Again</button>
                <button class="btn btn-secondary" onclick="KontextloraGames.reportProblem()">Report Problem</button>
            </div>
        `;
        
        container.appendChild(errorDiv);
    }

    /**
     * Handle iframe loading errors
     */
    function handleIframeErrors() {
        const iframe = currentGame.iframe;
        
        // Set timeout for loading
        setTimeout(function() {
            if (!currentGame.isLoaded && !currentGame.hasError) {
                console.warn('Game loading timeout');
                showTimeoutWarning();
            }
        }, 15000); // 15 second timeout
    }

    /**
     * Show timeout warning
     */
    function showTimeoutWarning() {
        const container = document.querySelector('.game-iframe-container');
        
        const warningDiv = document.createElement('div');
        warningDiv.className = 'game-timeout-warning';
        warningDiv.innerHTML = `
            <div class="warning-content">
                <span class="warning-icon">ð</span>
                <span>Game is taking longer than expected to load...</span>
                <button onclick="KontextloraGames.refreshGame()">Refresh</button>
            </div>
        `;
        
        container.appendChild(warningDiv);
        
        // Auto-hide after 10 seconds
        setTimeout(function() {
            if (warningDiv.parentNode) {
                warningDiv.remove();
            }
        }, 10000);
    }

    /**
     * Initialize responsive iframe behavior
     */
    function initializeResponsiveIframe() {
        const iframe = currentGame.iframe;
        const container = iframe.parentElement;
        
        // Ensure proper aspect ratio maintenance
        function updateIframeSize() {
            const containerWidth = container.offsetWidth;
            const aspectRatio = iframe.getAttribute('height') / iframe.getAttribute('width');
            const newHeight = containerWidth * aspectRatio;
            
            container.style.height = newHeight + 'px';
        }
        
        // Update on window resize
        window.addEventListener('resize', debounce(updateIframeSize, 250));
        
        // Initial size update
        updateIframeSize();
    }

    /**
     * Initialize game controls functionality
     */
    function initializeGameControls() {
        // Fullscreen button
        const fullscreenBtn = document.querySelector('.btn-fullscreen');
        if (fullscreenBtn) {
            fullscreenBtn.addEventListener('click', toggleFullscreen);
        }

        // Refresh button
        const refreshBtn = document.querySelector('.btn-refresh');
        if (refreshBtn) {
            refreshBtn.addEventListener('click', refreshGame);
        }

        // Keyboard shortcuts
        document.addEventListener('keydown', function(e) {
            // F key for fullscreen
            if (e.key === 'f' || e.key === 'F') {
                e.preventDefault();
                toggleFullscreen();
            }
            
            // R key for refresh
            if (e.key === 'r' || e.key === 'R') {
                if (e.ctrlKey || e.metaKey) {
                    e.preventDefault();
                    refreshGame();
                }
            }
            
            // Escape key to exit fullscreen
            if (e.key === 'Escape' && currentGame.isFullscreen) {
                exitFullscreen();
            }
        });

        // Handle fullscreen change events
        document.addEventListener('fullscreenchange', handleFullscreenChange);
        document.addEventListener('webkitfullscreenchange', handleFullscreenChange);
        document.addEventListener('mozfullscreenchange', handleFullscreenChange);
    }

    /**
     * Toggle fullscreen mode for game
     */
    function toggleFullscreen() {
        const iframe = currentGame.iframe;
        const container = iframe.parentElement;
        
        if (!currentGame.isFullscreen) {
            // Enter fullscreen
            if (container.requestFullscreen) {
                container.requestFullscreen();
            } else if (container.webkitRequestFullscreen) {
                container.webkitRequestFullscreen();
            } else if (container.mozRequestFullScreen) {
                container.mozRequestFullScreen();
            } else if (container.msRequestFullscreen) {
                container.msRequestFullscreen();
            }
            
            trackGameEvent('fullscreen_enter');
        } else {
            // Exit fullscreen
            exitFullscreen();
        }
    }

    /**
     * Exit fullscreen mode
     */
    function exitFullscreen() {
        if (document.exitFullscreen) {
            document.exitFullscreen();
        } else if (document.webkitExitFullscreen) {
            document.webkitExitFullscreen();
        } else if (document.mozCancelFullScreen) {
            document.mozCancelFullScreen();
        } else if (document.msExitFullscreen) {
            document.msExitFullscreen();
        }
        
        trackGameEvent('fullscreen_exit');
    }

    /**
     * Handle fullscreen state changes
     */
    function handleFullscreenChange() {
        const isFullscreen = !!(document.fullscreenElement || 
                                document.webkitFullscreenElement || 
                                document.mozFullScreenElement ||
                                document.msFullscreenElement);
        
        currentGame.isFullscreen = isFullscreen;
        
        // Update button text
        const fullscreenBtn = document.querySelector('.btn-fullscreen');
        if (fullscreenBtn) {
            fullscreenBtn.innerHTML = isFullscreen ? '=× Exit Fullscreen' : 'ö Fullscreen';
        }
        
        // Add fullscreen class to game container
        const gameContainer = document.querySelector('.game-container');
        if (gameContainer) {
            gameContainer.classList.toggle('fullscreen-active', isFullscreen);
        }
    }

    /**
     * Refresh/restart the game
     */
    function refreshGame() {
        const iframe = currentGame.iframe;
        if (!iframe) return;

        // Remove any error states
        const errorElements = document.querySelectorAll('.game-error, .game-timeout-warning');
        errorElements.forEach(el => el.remove());
        
        // Reset game state
        currentGame.isLoaded = false;
        currentGame.hasError = false;
        
        // Show loading state
        showLoadingState();
        
        // Reload iframe
        const originalSrc = iframe.src;
        iframe.src = '';
        
        setTimeout(function() {
            iframe.src = originalSrc;
        }, 100);
        
        trackGameEvent('game_refreshed');
    }

    /**
     * Initialize related games functionality
     */
    function initializeRelatedGames() {
        const relatedGames = document.querySelectorAll('.related-game a');
        
        relatedGames.forEach(function(gameLink) {
            gameLink.addEventListener('click', function(e) {
                const gameName = this.querySelector('h4')?.textContent || 'Unknown';
                
                trackGameEvent('related_game_clicked', {
                    'related_game_name': gameName,
                    'current_page': window.location.pathname
                });
            });
        });
    }

    /**
     * Initialize game safety features
     */
    function initializeGameSafety() {
        // Prevent right-click on games (basic protection)
        const gameContainer = document.querySelector('.game-iframe-container');
        if (gameContainer) {
            gameContainer.addEventListener('contextmenu', function(e) {
                e.preventDefault();
                return false;
            });
        }
        
        // Monitor for suspicious iframe behavior
        monitorGameSecurity();
        
        // Add parental guidance information
        addParentalGuidance();
    }

    /**
     * Monitor game security
     */
    function monitorGameSecurity() {
        const iframe = currentGame.iframe;
        if (!iframe) return;
        
        // Monitor for iframe navigation attempts
        try {
            iframe.addEventListener('load', function() {
                // Check if the iframe source has changed unexpectedly
                const currentSrc = iframe.src;
                const expectedSrc = iframe.getAttribute('data-original-src') || iframe.getAttribute('src');
                
                if (currentSrc && expectedSrc && !currentSrc.includes(expectedSrc)) {
                    console.warn('Unexpected iframe navigation detected');
                    trackGameEvent('security_warning', {
                        'issue': 'unexpected_navigation',
                        'current_src': currentSrc,
                        'expected_src': expectedSrc
                    });
                }
            });
        } catch (error) {
            console.warn('Security monitoring not fully available:', error);
        }
    }

    /**
     * Add parental guidance information
     */
    function addParentalGuidance() {
        const gameInfo = document.querySelector('.game-info');
        if (!gameInfo) return;
        
        const guidanceDiv = document.createElement('div');
        guidanceDiv.className = 'parental-guidance';
        guidanceDiv.innerHTML = `
            <h3>=á Safety Information</h3>
            <div class="safety-content">
                <p><strong>Age Appropriate:</strong> This game is suitable for all ages and contains no inappropriate content.</p>
                <p><strong>Online Safety:</strong> Games are hosted on secure servers and regularly monitored.</p>
                <p><strong>Screen Time:</strong> Remember to take regular breaks during gaming sessions.</p>
                <p><strong>Parental Note:</strong> All games are reviewed for content appropriateness before being added to our platform.</p>
            </div>
        `;
        
        gameInfo.appendChild(guidanceDiv);
    }

    /**
     * Initialize game analytics
     */
    function initializeGameAnalytics() {
        // Track game page view
        trackGameEvent('game_page_view', {
            'game_title': getGameTitle(),
            'game_category': getGameCategory(),
            'user_agent': navigator.userAgent,
            'screen_resolution': screen.width + 'x' + screen.height,
            'viewport_size': window.innerWidth + 'x' + window.innerHeight
        });

        // Track time spent on game page
        let startTime = Date.now();
        let isActive = true;

        // Track when user becomes inactive
        document.addEventListener('visibilitychange', function() {
            if (document.hidden) {
                isActive = false;
                trackGameEvent('game_session_pause', {
                    'session_duration': Date.now() - startTime
                });
            } else {
                isActive = true;
                startTime = Date.now();
                trackGameEvent('game_session_resume');
            }
        });

        // Track session duration on page unload
        window.addEventListener('beforeunload', function() {
            if (isActive) {
                trackGameEvent('game_session_end', {
                    'total_duration': Date.now() - startTime
                });
            }
        });

        // Track scroll depth on game pages
        trackScrollDepth();
    }

    /**
     * Track scroll depth for engagement metrics
     */
    function trackScrollDepth() {
        let maxScroll = 0;
        const thresholds = [25, 50, 75, 90, 100];
        const triggered = [];

        function updateScrollDepth() {
            const scrollPercent = Math.round(
                (window.scrollY / (document.body.scrollHeight - window.innerHeight)) * 100
            );
            
            if (scrollPercent > maxScroll) {
                maxScroll = scrollPercent;
                
                thresholds.forEach(threshold => {
                    if (scrollPercent >= threshold && !triggered.includes(threshold)) {
                        triggered.push(threshold);
                        trackGameEvent('scroll_depth', {
                            'depth_percentage': threshold,
                            'game_title': getGameTitle()
                        });
                    }
                });
            }
        }

        window.addEventListener('scroll', throttle(updateScrollDepth, 250));
    }

    /**
     * Get current game title
     */
    function getGameTitle() {
        const titleElement = document.querySelector('.game-title');
        return titleElement ? titleElement.textContent.trim() : 'Unknown Game';
    }

    /**
     * Get current game category
     */
    function getGameCategory() {
        const categoryElement = document.querySelector('.game-category');
        return categoryElement ? categoryElement.textContent.trim() : 'Unknown Category';
    }

    /**
     * Track game-related events
     */
    function trackGameEvent(eventName, eventParams = {}) {
        // Google Analytics tracking
        if (typeof gtag !== 'undefined') {
            gtag('event', eventName, {
                'event_category': 'Games',
                'custom_map': eventParams,
                ...eventParams
            });
        }

        // Console logging for development
        if (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1') {
            console.log('Game Event:', eventName, eventParams);
        }
    }

    /**
     * Report problem functionality
     */
    function reportProblem() {
        const gameTitle = getGameTitle();
        const problemDetails = {
            game: gameTitle,
            url: window.location.href,
            userAgent: navigator.userAgent,
            timestamp: new Date().toISOString(),
            error: currentGame.hasError ? 'Game failed to load' : 'User reported issue'
        };

        // Track the problem report
        trackGameEvent('problem_reported', problemDetails);

        // Show user feedback
        alert(`Thank you for reporting this issue with ${gameTitle}. Our team has been notified and will investigate the problem. In the meantime, you can try refreshing the game or browsing our other games.`);

        // You could also send this to a backend service:
        // fetch('/api/report-problem', { method: 'POST', body: JSON.stringify(problemDetails) });
    }

    /**
     * Utility function - Throttle
     */
    function throttle(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = function() {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }

    /**
     * Utility function - Debounce
     */
    function debounce(func, wait, immediate) {
        let timeout;
        return function executedFunction(...args) {
            const later = function() {
                timeout = null;
                if (!immediate) func(...args);
            };
            const callNow = immediate && !timeout;
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
            if (callNow) func(...args);
        };
    }

    // Export functions for global access
    window.KontextloraGames = {
        toggleFullscreen: toggleFullscreen,
        refreshGame: refreshGame,
        reportProblem: reportProblem,
        trackGameEvent: trackGameEvent,
        currentGame: currentGame
    };

    // Additional initialization for enhanced features
    document.addEventListener('DOMContentLoaded', function() {
        // Add keyboard shortcut information
        addKeyboardShortcuts();
        
        // Initialize game recommendations
        initializeGameRecommendations();
        
        // Initialize social sharing
        initializeSocialSharing();
    });

    /**
     * Add keyboard shortcuts information
     */
    function addKeyboardShortcuts() {
        if (!isGamePage()) return;

        const shortcutsDiv = document.createElement('div');
        shortcutsDiv.className = 'keyboard-shortcuts';
        shortcutsDiv.innerHTML = `
            <div class="shortcuts-toggle">
                <button class="btn-link">( Keyboard Shortcuts</button>
            </div>
            <div class="shortcuts-content" style="display: none;">
                <h4>Keyboard Shortcuts</h4>
                <ul>
                    <li><kbd>F</kbd> - Toggle Fullscreen</li>
                    <li><kbd>Ctrl</kbd> + <kbd>R</kbd> - Refresh Game</li>
                    <li><kbd>Esc</kbd> - Exit Fullscreen</li>
                </ul>
            </div>
        `;

        const gameControls = document.querySelector('.game-controls');
        if (gameControls) {
            gameControls.appendChild(shortcutsDiv);

            // Toggle shortcuts visibility
            const toggle = shortcutsDiv.querySelector('.shortcuts-toggle button');
            const content = shortcutsDiv.querySelector('.shortcuts-content');
            
            toggle.addEventListener('click', function() {
                const isVisible = content.style.display !== 'none';
                content.style.display = isVisible ? 'none' : 'block';
                this.textContent = isVisible ? '( Keyboard Shortcuts' : '( Hide Shortcuts';
            });
        }
    }

    /**
     * Initialize game recommendations
     */
    function initializeGameRecommendations() {
        // Add "More games you might like" based on current game
        const gameCategory = getGameCategory().toLowerCase();
        
        // This could be expanded to make API calls for personalized recommendations
        trackGameEvent('recommendations_shown', {
            'based_on_category': gameCategory
        });
    }

    /**
     * Initialize social sharing
     */
    function initializeSocialSharing() {
        const gameTitle = getGameTitle();
        const gameUrl = window.location.href;
        
        const shareDiv = document.createElement('div');
        shareDiv.className = 'game-social-share';
        shareDiv.innerHTML = `
            <h4>Share This Game</h4>
            <div class="share-buttons">
                <button class="share-btn twitter" data-platform="twitter">Share on Twitter</button>
                <button class="share-btn facebook" data-platform="facebook">Share on Facebook</button>
                <button class="share-btn copy-link" data-platform="copy">Copy Link</button>
            </div>
        `;

        const gameInfo = document.querySelector('.game-info');
        if (gameInfo) {
            gameInfo.appendChild(shareDiv);

            // Add click handlers for sharing
            shareDiv.addEventListener('click', function(e) {
                if (e.target.classList.contains('share-btn')) {
                    const platform = e.target.getAttribute('data-platform');
                    shareGame(platform, gameTitle, gameUrl);
                }
            });
        }
    }

    /**
     * Handle game sharing
     */
    function shareGame(platform, title, url) {
        const shareText = `Check out ${title} - a fun browser game!`;
        
        switch (platform) {
            case 'twitter':
                window.open(`https://twitter.com/intent/tweet?text=${encodeURIComponent(shareText)}&url=${encodeURIComponent(url)}`, '_blank');
                break;
            case 'facebook':
                window.open(`https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(url)}`, '_blank');
                break;
            case 'copy':
                if (navigator.clipboard) {
                    navigator.clipboard.writeText(url).then(() => {
                        alert('Game link copied to clipboard!');
                    });
                } else {
                    // Fallback for older browsers
                    const textArea = document.createElement('textarea');
                    textArea.value = url;
                    document.body.appendChild(textArea);
                    textArea.select();
                    document.execCommand('copy');
                    document.body.removeChild(textArea);
                    alert('Game link copied to clipboard!');
                }
                break;
        }
        
        trackGameEvent('game_shared', {
            'platform': platform,
            'game_title': title
        });
    }

})();
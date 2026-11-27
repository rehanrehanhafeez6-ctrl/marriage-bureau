from django.db import models


class Interest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]

    sender = models.ForeignKey('profiles.Profile', on_delete=models.CASCADE,
                               related_name='sent_interests')
    receiver = models.ForeignKey('profiles.Profile', on_delete=models.CASCADE,
                                 related_name='received_interests')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('sender', 'receiver')

    def __str__(self):
        return str(self.sender) + ' -> ' + str(self.receiver)